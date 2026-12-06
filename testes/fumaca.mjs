// Teste de fumaça: o mínimo para saber que o site gerado não quebrou, em poucos segundos, antes da bateria inteira.
// Nos dois idiomas, cada página do guia interativo abre pelo endereço com o título, cada página de leitura responde,
// o guia completo e o PDF existem, e nada aparece de erro no console.
import fs from 'node:fs';
import path from 'node:path';
import { navegador, isolar, relatorio, sleep, sozinho, esperar, SITE, CELULAR } from './comum.mjs';

export async function rodar(url) {
  const r = relatorio('Fumaça');
  const b = await navegador();
  const p = await b.newPage();
  const erros = [];
  await isolar(p, erros);
  await p.setViewport(CELULAR);
  for (const lingua of ['', 'en/']) {
    await p.goto(url + lingua, { waitUntil: 'networkidle0' });
    const rotas = await p.$$eval('article.page', (a) => a.map((x) => x.dataset.route));
    const fechadas = [];
    for (const rota of rotas) {
      await p.evaluate((x) => { location.hash = x; }, rota);
      const ok = await esperar(p, (x) => { const a = document.getElementById('page-' + x); return a && !a.hidden && a.querySelector('h1'); }, rota, 15000);
      if (!ok) fechadas.push(rota);
    }
    r.ok(`${lingua || 'pt'}: as ${rotas.length} páginas do guia interativo abrem pelo endereço`, rotas.length >= 18 && !fechadas.length, fechadas);
    const sem = [];
    for (const rota of rotas.filter((x) => x !== 'inicio')) {
      const status = await p.evaluate((u) => fetch(u, { cache: 'no-store' }).then((x) => x.status), url + lingua + rota + '/');
      await p.goto(url + lingua + rota + '/', { waitUntil: 'domcontentloaded' });
      if (status !== 200 || !(await p.$('main h1'))) sem.push(`${rota} (${status})`);
    }
    r.ok(`${lingua || 'pt'}: as páginas de leitura respondem, com título`, !sem.length, sem);
    const completo = fs.existsSync(path.join(SITE, lingua, 'guia-completo', 'index.html'));
    const pdf = fs.existsSync(path.join(SITE, lingua, 'guia-dp666.pdf'));
    r.ok(`${lingua || 'pt'}: o guia completo e o PDF existem`, completo && pdf, { completo, pdf });
  }
  await sleep(100);
  r.ok('sem erros no console', !erros.length, erros.slice(0, 5));
  await b.close();
  return r.fim();
}

await sozinho(import.meta, rodar);
