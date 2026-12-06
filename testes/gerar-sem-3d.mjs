// Gera as imagens fixas que o guia mostra quando o navegador não tem WebGL (sem 3D): a placa em blocos (Hardware) e os
// módulos ESP32 em escala (Laboratório), no tema claro; a placa nos dois idiomas, por causa dos rótulos. São fotos de tela das próprias visões 3D do
// guia (a placa com os rótulos; o ESP32 só o modelo, porque a tabela da página tem os pinos). Rode de novo quando
// mudar uma dessas visões:
//
//   python3 site/build.py && node testes/gerar-sem-3d.mjs
//
// Saem em site/img/sem3d-placa-pt.webp, sem3d-placa-en.webp e sem3d-esp32.webp; o tamanho de cada uma vai para
// site/img/sem3d.json, que o build lê para escrever width e height.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import puppeteer from 'puppeteer-core';
import { chrome, servir, sleep } from './comum.mjs';

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const IMG = path.join(AQUI, '..', 'site', 'img');
const { servidor, url } = await servir();
const b = await puppeteer.launch({ executablePath: chrome(), headless: true, args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
const p = await b.newPage();
await p.emulateMediaFeatures([{ name: 'prefers-color-scheme', value: 'light' }, { name: 'prefers-reduced-motion', value: 'reduce' }]);
await p.setViewport({ width: 900, height: 1000, deviceScaleFactor: 2 });
const tamanhos = {};

async function foto(nome, alvo) {
  await sleep(2500);   // a cena assenta e os rótulos se posicionam
  const el = await p.$(alvo);
  const caixa = await el.boundingBox();
  const destino = path.join(IMG, nome + '.webp');
  await el.screenshot({ path: destino, type: 'webp', quality: 82 });
  tamanhos[nome] = [Math.round(caixa.width), Math.round(caixa.height)];
  console.log('ok', path.relative(path.join(AQUI, '..'), destino), tamanhos[nome].join('×'), Math.round(fs.statSync(destino).size / 1024) + ' KB');
}

for (const lingua of ['pt', 'en']) {
  const base = url + (lingua === 'en' ? 'en/' : '');
  await p.goto(base + '#hardware', { waitUntil: 'networkidle0' });
  await p.waitForSelector('#tool-placa .pl-stage canvas', { timeout: 30000 });
  await p.$eval('#tool-placa', (x) => x.scrollIntoView());
  await foto('sem3d-placa-' + lingua, '#tool-placa .pl-stage');

  if (lingua === 'en') continue;   // o modelo do ESP32 não tem texto: uma imagem serve aos dois idiomas
  await p.goto(base + '#laboratorio', { waitUntil: 'networkidle0' });
  await p.$eval('#page-laboratorio [data-viewer3d-open]', (x) => { x.scrollIntoView(); x.click(); });
  await p.waitForSelector('#page-laboratorio .viewer3d canvas', { timeout: 30000 });
  await foto('sem3d-esp32', '#page-laboratorio .viewer3d .v3-stage');
}
fs.writeFileSync(path.join(IMG, 'sem3d.json'), JSON.stringify(tamanhos, null, 2) + '\n');
await b.close();
servidor.close();
