// O guia inteiro num PDF, nos dois idiomas, feito a partir do guia completo (guia-completo/, gerado pelo build), com o
// mesmo Chrome dos testes. O CI roda depois do build, antes dos testes, e o PDF vai junto para o site:
//
//   python3 site/build.py && node testes/gerar-pdf.mjs
//
// Saem site/preview/guia-dp666.pdf e site/preview/en/guia-dp666.pdf (o link fica na página do guia completo).
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import puppeteer from 'puppeteer-core';
import { chrome, servir, isolar, sleep, SITE } from './comum.mjs';

// O PDF leva as letras desta máquina. Os nomes do menu em chinês, que a pessoa procura na tela do rádio, precisam de
// uma fonte chinesa; sem ela, o Chrome desenha quadradinhos e não avisa.
let chinesas = null;
try { chinesas = execFileSync('fc-list', [':lang=zh-cn', 'family'], { encoding: 'utf8' }).trim(); } catch { /* sem fontconfig (Mac, Windows): o sistema já traz as letras */ }
if (chinesas === '') {
  console.error('Falta uma fonte com letras chinesas, e o PDF sairia com quadradinhos. No Ubuntu: sudo apt install fonts-noto-cjk');
  process.exit(1);
}

const { servidor, url } = await servir();
const b = await puppeteer.launch({ executablePath: chrome(), headless: true, args: ['--no-sandbox'] });
const p = await b.newPage();
await isolar(p, []);
await p.emulateMediaFeatures([{ name: 'prefers-color-scheme', value: 'light' }]);
const RODAPE = {
  pt: 'DP-666: o guia definitivo · mflipe.github.io/guia-dp666 · CC BY 4.0 · página <span class="pageNumber"></span> de <span class="totalPages"></span>',
  en: 'DP-666: the definitive guide · mflipe.github.io/guia-dp666 · CC BY 4.0 · page <span class="pageNumber"></span> of <span class="totalPages"></span>',
};
for (const lingua of ['pt', 'en']) {
  const pasta = lingua === 'en' ? 'en/' : '';
  await p.goto(url + pasta + 'guia-completo/', { waitUntil: 'networkidle0' });
  await p.evaluate(() => document.fonts.ready);
  await sleep(300);
  const destino = path.join(SITE, pasta, 'guia-dp666.pdf');
  await p.pdf({
    path: destino, format: 'A4', printBackground: false, outline: true, tagged: true,
    margin: { top: '16mm', bottom: '18mm', left: '16mm', right: '16mm' },
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: `<div style="width:100%;font:8px sans-serif;color:#555;text-align:center">${RODAPE[lingua]}</div>`,
  });
  console.log('ok', path.relative(path.join(SITE, '..', '..'), destino), Math.round(fs.statSync(destino).size / 1024) + ' KB');
}
await b.close();
servidor.close();
