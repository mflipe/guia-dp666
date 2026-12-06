// Mede o peso e o tempo de carregamento do guia gerado, como o GitHub Pages o entrega (com gzip), em dois cenários:
// rede rápida e um celular em 4G lento (o perfil do Lighthouse: 150 ms de ida e volta, 1,6 Mbit/s, processador 4x mais
// lento). Mede também o peso dos visualizadores 3D, que só carregam quando a pessoa abre um deles.
//
//   python3 site/build.py
//   node testes/medir.mjs            imprime as tabelas (em Markdown, para colar no docs/INVENTARIO.md)
//
// Os números variam de uma máquina para outra; servem para comparar versões do guia na mesma máquina.
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import zlib from 'node:zlib';
import { SITE, navegador } from './comum.mjs';

const TIPOS = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8',
  '.json': 'application/json', '.webmanifest': 'application/manifest+json', '.xml': 'application/xml',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.woff2': 'font/woff2',
};
const COMPRIME = /^(text\/|application\/(json|xml|manifest)|image\/svg)/;
const kb = (n) => (n / 1024).toFixed(0) + ' KB';
const gz = (f) => zlib.gzipSync(fs.readFileSync(f), { level: 6 }).length;

// servidor com gzip, como o GitHub Pages
function servir() {
  const cache = new Map();
  return new Promise((pronto) => {
    const s = http.createServer((req, res) => {
      const u = decodeURIComponent(new URL(req.url, 'http://local').pathname);
      let f = path.join(SITE, u);
      if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
      if (!f.startsWith(SITE) || !fs.existsSync(f)) { res.writeHead(404); res.end(); return; }
      const tipo = TIPOS[path.extname(f)] || 'application/octet-stream';
      let corpo = fs.readFileSync(f);
      const cab = { 'content-type': tipo, 'cache-control': 'no-store' };
      if (COMPRIME.test(tipo) && /gzip/.test(req.headers['accept-encoding'] || '')) {
        if (!cache.has(f)) cache.set(f, zlib.gzipSync(corpo, { level: 6 }));
        corpo = cache.get(f); cab['content-encoding'] = 'gzip';
      }
      res.writeHead(200, cab); res.end(corpo);
    });
    s.listen(0, '127.0.0.1', () => pronto({ s, url: `http://127.0.0.1:${s.address().port}/` }));
  });
}

async function medir(b, url, lento) {
  const ctx = await b.createBrowserContext();   // contexto novo a cada medida: sem cache e sem o service worker da anterior
  const p = await ctx.newPage();
  await p.setViewport({ width: 390, height: 844, deviceScaleFactor: 1, isMobile: true, hasTouch: true });
  const cdp = await p.target().createCDPSession();
  await cdp.send('Network.enable');
  await cdp.send('Network.setCacheDisabled', { cacheDisabled: true });
  await cdp.send('Network.setBypassServiceWorker', { bypass: true });
  if (lento) {
    await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6e6 / 8, uploadThroughput: 750e3 / 8 });
    await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
  }
  const tipos = new Map(), bytes = {};
  cdp.on('Network.responseReceived', (e) => tipos.set(e.requestId, e.type));
  cdp.on('Network.loadingFinished', (e) => { const t = tipos.get(e.requestId) || 'Other'; bytes[t] = (bytes[t] || 0) + e.encodedDataLength; });
  await p.evaluateOnNewDocument(() => {
    window.__lcp = 0;
    new PerformanceObserver((l) => { for (const e of l.getEntries()) window.__lcp = e.startTime; }).observe({ type: 'largest-contentful-paint', buffered: true });
  });
  await p.goto(url, { waitUntil: 'load', timeout: 120000 });
  await new Promise((r) => setTimeout(r, 1500));
  const t = await p.evaluate(() => {
    const n = performance.getEntriesByType('navigation')[0];
    const fcp = performance.getEntriesByName('first-contentful-paint')[0];
    return { dcl: n.domContentLoadedEventEnd, load: n.loadEventEnd, fcp: fcp ? fcp.startTime : 0, lcp: window.__lcp };
  });
  await ctx.close();
  return { t, bytes };
}

const { s, url } = await servir();
const b = await navegador();
const PAGINAS = [['Guia interativo (início)', ''], ['Guia interativo em inglês', 'en/'], ['Página de leitura (Problemas)', 'problemas/']];
console.log('| Página | Cenário | Baixado (gzip) | Documento | CSS | JS | Letras | Imagens | 1ª pintura | Maior pintura | Carregada |');
console.log('|---|---|---|---|---|---|---|---|---|---|---|');
for (const [nome, rota] of PAGINAS) {
  for (const lento of [false, true]) {
    const { t, bytes } = await medir(b, url + rota, lento);
    const total = Object.values(bytes).reduce((a, c) => a + c, 0);
    const ms = (x) => (x / 1000).toFixed(1).replace('.', ',') + ' s';
    console.log(`| ${nome} | ${lento ? '4G lento' : 'rede rápida'} | ${kb(total)} | ${kb(bytes.Document || 0)} | ${kb(bytes.Stylesheet || 0)} | ${kb(bytes.Script || 0)} | ${kb(bytes.Font || 0)} | ${kb(bytes.Image || 0)} | ${ms(t.fcp)} | ${ms(t.lcp)} | ${ms(t.load)} |`);
  }
}
await b.close(); s.close();

console.log('\n| Peça que carrega sob demanda | Tamanho | Com gzip |');
console.log('|---|---|---|');
const sob = [['js/viewer3d.js', 'Visualizadores 3D (painel, placa, ESP32, rádio por fotos), português'], ['js/viewer3d.en.js', 'Os mesmos, em inglês']];
for (const [f, nome] of sob) { const c = path.join(SITE, f); if (fs.existsSync(c)) console.log(`| ${nome} (\`${f}\`) | ${kb(fs.statSync(c).size)} | ${kb(gz(c))} |`); }
const fotos = fs.readdirSync(path.join(SITE, 'img')).filter((f) => f.startsWith('dp666-3d-'));
const somaFotos = fotos.reduce((a, f) => a + fs.statSync(path.join(SITE, 'img', f)).size, 0);
console.log(`| Texturas do rádio 3D (${fotos.length} imagens \`img/dp666-3d-*.webp\`) | ${kb(somaFotos)} | (WebP, sem gzip) |`);
const radio = fs.readdirSync(path.join(SITE, 'radio')).map((f) => path.join(SITE, 'radio', f));
console.log(`| Rádio virtual (\`radio/\`, ${radio.length} arquivos) | ${kb(radio.reduce((a, f) => a + fs.statSync(f).size, 0))} | ${kb(radio.reduce((a, f) => a + gz(f), 0))} |`);
