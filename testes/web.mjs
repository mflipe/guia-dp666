// O que o site entrega além das páginas: o manifesto e os ícones do app instalado, o service worker (o guia abre
// sem internet depois da primeira visita, sem tocar nas prévias), as etiquetas de compartilhamento, as páginas de
// leitura com endereço próprio e o mapa do site.
import fs from 'node:fs';
import path from 'node:path';
import { navegador, isolar, relatorio, sleep, sozinho, esperar, servir, SITE, COMPUTADOR } from './comum.mjs';

const PUBLICO = 'https://mflipe.github.io/guia-dp666/';

export async function rodar(url) {
  const r = relatorio('Site: app instalável, offline, compartilhamento e endereços por página');
  const b = await navegador();
  const erros = [];
  // cada parte num contexto novo, sem o service worker da parte anterior
  const novaPagina = async () => {
    const ctx = await b.createBrowserContext();
    const pg = await ctx.newPage();
    await isolar(pg, erros);
    await pg.setViewport(COMPUTADOR);
    return pg;
  };
  let p = await novaPagina();
  const pega = (u) => p.evaluate(async (u) => { const x = await fetch(u, { cache: 'no-store' }); return { status: x.status, tipo: x.headers.get('content-type'), texto: x.headers.get('content-type').startsWith('image') ? '' : await x.text() }; }, u);

  // ---------------------------------------------------------------- manifesto, ícones e etiquetas
  await p.goto(url, { waitUntil: 'networkidle0' });
  for (const [lingua, nome] of [['', 'DP-666: o guia definitivo'], ['en/', 'DP-666: the definitive guide']]) {
    const m = await pega(url + lingua + 'manifest.webmanifest');
    let j = {};
    try { j = JSON.parse(m.texto); } catch { /* fica vazio e falha abaixo */ }
    r.ok(`manifesto ${lingua || 'pt'}: nome, início, tela cheia e ícone para máscara`, m.status === 200 && j.name === nome && j.start_url === './' &&
      j.display === 'standalone' && j.icons.some((i) => i.purpose === 'maskable' && i.sizes === '512x512'), j);
    let icones = true;
    for (const i of j.icons || []) {
      const x = await pega(new URL(i.src, url + lingua + 'manifest.webmanifest').href);
      icones = icones && x.status === 200 && x.tipo === 'image/png';
    }
    r.ok(`manifesto ${lingua || 'pt'}: os ícones existem`, icones);
  }
  for (const [lingua, canon] of [['', PUBLICO], ['en/', PUBLICO + 'en/']]) {
    await p.goto(url + lingua, { waitUntil: 'networkidle0' });
    const cab = await p.evaluate(() => ({
      canon: (document.querySelector('link[rel=canonical]') || {}).href,
      og: Object.fromEntries([...document.querySelectorAll('meta[property^="og:"]')].map((m) => [m.getAttribute('property'), m.content])),
      icones: [...document.querySelectorAll('link[rel~=icon], link[rel=apple-touch-icon], link[rel=manifest]')].map((l) => l.href),
      google: [...document.querySelectorAll('link[href*="googleapis"], link[href*="gstatic"]')].length,
    }));
    r.ok(`início ${lingua || 'pt'}: endereço canônico e etiquetas de compartilhamento`, cab.canon === canon && cab.og['og:url'] === canon &&
      cab.og['og:image'] === `${PUBLICO}img/compartilhar-${lingua ? 'en' : 'pt'}.png` && !!cab.og['og:title'], cab);
    let ok = true;
    for (const u of cab.icones) ok = ok && (await pega(u)).status === 200;
    r.ok(`início ${lingua || 'pt'}: ícones e manifesto respondem, e nada vem do Google Fonts`, ok && cab.google === 0, cab.icones);
  }
  const fontes = await p.evaluate(async () => { await document.fonts.ready; return [...document.fonts].filter((f) => f.status === 'loaded').map((f) => f.family); });
  r.ok('as fontes de letra carregam do próprio site', ['Geist', 'Tektur'].every((f) => fontes.some((x) => x.replace(/"/g, '') === f)), fontes);
  for (const l of ['pt', 'en']) {
    const img = path.join(SITE, 'img', `compartilhar-${l}.png`);
    const cab = fs.existsSync(img) ? fs.readFileSync(img).subarray(16, 24) : Buffer.alloc(8);
    r.ok(`imagem de compartilhamento ${l}: 1200×630`, cab.readUInt32BE(0) === 1200 && cab.readUInt32BE(4) === 630);
  }

  // ---------------------------------------------------------------- páginas de leitura
  p = await novaPagina();
  await p.goto(url, { waitUntil: 'networkidle0' });
  const rotas = (await p.$$eval('article.page', (a) => a.map((x) => x.dataset.route))).filter((x) => x !== 'inicio');
  for (const lingua of ['', 'en/']) {
    await p.goto(url + lingua, { waitUntil: 'networkidle0' });
    const titulos = await p.$$eval('article.page', (a) => Object.fromEntries(a.map((x) => [x.dataset.route, (x.querySelector('h1') || {}).textContent || ''])));
    const problemas = [];
    for (const rota of rotas) {
      await p.goto(url + lingua + rota + '/', { waitUntil: 'domcontentloaded' });
      const status = await p.evaluate(() => performance.getEntriesByType('navigation')[0].responseStatus);
      const canon = PUBLICO + lingua + rota + '/';
      const info = await p.evaluate(() => ({
        h1: (document.querySelector('h1') || {}).textContent, canon: (document.querySelector('link[rel=canonical]') || {}).href,
        og: (document.querySelector('meta[property="og:url"]') || {}).content, desc: (document.querySelector('meta[name=description]') || {}).content,
        alt: [...document.querySelectorAll('link[rel=alternate][hreflang]')].map((l) => l.hreflang + ' ' + l.href),
        abrir: (document.querySelector('.le-abrir') || {}).href,
        quebrados: [...document.querySelectorAll('a[href^="#"]')].map((a) => a.getAttribute('href')).filter((h) => h.length > 1 && !document.getElementById(decodeURIComponent(h.slice(1)))),
        ferramentas: document.querySelectorAll('.tool-embed, [data-viewer3d-open]').length,
        internos: [...document.querySelectorAll('main a[href^="../"]')].map((a) => a.href),
      }));
      const falta = [];
      if (status !== 200) falta.push('status ' + status);
      if (info.h1 !== titulos[rota].trim()) falta.push('h1 ' + info.h1);
      if (info.canon !== canon || info.og !== canon) falta.push('canônico ' + info.canon);
      if (!info.desc) falta.push('descrição');
      if (info.alt.length !== 2) falta.push('hreflang');
      if (info.abrir !== url + lingua + '#' + rota) falta.push('abrir ' + info.abrir);
      if (info.quebrados.length) falta.push('âncoras ' + info.quebrados.slice(0, 3).join(' '));
      if (info.ferramentas) falta.push('ferramenta sem trocar');
      if (falta.length) problemas.push(rota + ': ' + falta.join(', '));
    }
    r.ok(`páginas de leitura ${lingua || 'pt'}: as ${rotas.length} abrem, com título, endereço canônico, hreflang e âncoras certas`, !problemas.length, problemas);
  }
  // os links entre páginas de leitura levam a páginas que existem
  const links = new Set();
  for (const lingua of ['', 'en/']) for (const rota of rotas) {
    const html = fs.readFileSync(path.join(SITE, lingua, rota, 'index.html'), 'utf8');
    for (const m of html.matchAll(/href="(\.\.\/[^"#]*)(#[^"]*)?"/g)) links.add(new URL(m[1], url + lingua + rota + '/').pathname);
  }
  const mortos = [...links].filter((u) => { const f = path.join(SITE, decodeURIComponent(u)); return !fs.existsSync(f.endsWith('/') ? path.join(f, 'index.html') : f); });
  r.ok('os links das páginas de leitura levam a arquivos que existem', !mortos.length, mortos.slice(0, 5));

  // ---------------------------------------------------------------- datas: verificação e revisão
  // cada página mostra, abaixo do título, o dia em que foi conferida contra as fontes (site/verificacao.json), com
  // link para Atualizações; a que não foi conferida mostra a última revisão com "a verificar". O rodapé não fala mais
  // em prévia e leva a Atualizações, que lista cada página conferida
  const verif = JSON.parse(fs.readFileSync(path.join(SITE, '..', 'verificacao.json'), 'utf8'));
  const escrever = (iso, en) => {
    const [a, m, d] = iso.split('-');
    const meses = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
    return en ? `${meses[+m - 1]} ${+d}, ${a}` : `${d}/${m}/${a}`;
  };
  const datasRuins = [];
  for (const lingua of ['', 'en/']) {
    const en = !!lingua;
    const spa = fs.readFileSync(path.join(SITE, lingua, 'index.html'), 'utf8');
    const rodape = (spa.match(/<footer class="site-foot">([\s\S]*?)<\/footer>/) || [])[1] || '';
    const ultima = escrever(Object.values(verif.paginas).sort().pop(), en);
    if (/Prévia|Preview/.test(rodape) || !rodape.includes(ultima) || !rodape.includes('href="#atualizacoes"')) datasRuins.push(`${lingua || 'pt'} rodapé`);
    for (const rota of rotas) {
      const h = fs.readFileSync(path.join(SITE, lingua, rota, 'index.html'), 'utf8');
      const linha = (h.match(/<p class="meta">([\s\S]*?)<\/p>/) || [])[1] || '';
      const dia = verif.paginas[rota];
      if (verif.historico.includes(rota)) {
        if (!new RegExp(en ? '^Updated ' : '^Atualizado em ').test(linha)) datasRuins.push(`${lingua}${rota}: ${linha}`);
      } else if (dia) {
        const esperado = `<a href="../atualizacoes/">${en ? 'Checked ' : 'Verificado em '}${escrever(dia, en)}</a>`;
        if (!linha.startsWith(esperado)) datasRuins.push(`${lingua}${rota}: ${linha}`);
      } else if (!(en ? /\(to be checked\)|^To be checked/ : /\(a verificar\)|^A verificar/).test(linha)) datasRuins.push(`${lingua}${rota}: ${linha}`);
    }
    const atual = fs.readFileSync(path.join(SITE, lingua, 'atualizacoes', 'index.html'), 'utf8');
    for (const rota of Object.keys(verif.paginas)) {
      const alvo = rota === 'inicio' ? 'href="../"' : `href="../${rota}/"`;
      if (!atual.includes(alvo)) datasRuins.push(`${lingua || 'pt'} Atualizações sem ${rota}`);
    }
  }
  // ---------------------------------------------------------------- primeiros passos e glossário
  // o Início leva aos primeiros passos logo abaixo do título; o glossário tem uns 30 termos, e a primeira vez de um
  // termo nas outras páginas leva a ele, uma vez só por página e sempre para um termo que existe
  const glRuins = [];
  for (const lingua of ['', 'en/']) {
    const spa = fs.readFileSync(path.join(SITE, lingua, 'index.html'), 'utf8');
    if (!/<p class="tt-comecar"><a class="btn-solid" href="#primeiros-passos">/.test(spa)) glRuins.push(`${lingua || 'pt'}: Início sem o atalho`);
    const termos = new Set([...spa.matchAll(/<dt id="glossario--([^"]+)">/g)].map((m) => m[1]));
    if (termos.size < 30) glRuins.push(`${lingua || 'pt'}: ${termos.size} termos`);
    for (const m of spa.matchAll(/<article class="page" id="page-([^"]+)"([\s\S]*?)<\/article>/g)) {
      const ligados = [...m[2].matchAll(/<a class="gl" href="#glossario--([^"]+)"/g)].map((x) => x[1]);
      const repetidos = ligados.filter((x, i) => ligados.indexOf(x) !== i), soltos = ligados.filter((x) => !termos.has(x));
      if (repetidos.length || soltos.length) glRuins.push(`${lingua}${m[1]}: ${repetidos.concat(soltos).join(' ')}`);
      if (!['glossario', 'fontes', 'ajustes', 'problemas'].includes(m[1]) && !ligados.length) glRuins.push(`${lingua}${m[1]}: nenhum termo ligado`);
    }
  }
  r.ok('primeiros passos no alto do Início; glossário com 30 termos ou mais; a primeira vez de cada termo leva a ele', !glRuins.length, glRuins.slice(0, 6));

  // ---------------------------------------------------------------- índice da página, novidade no Início e página de erro
  // cada página de leitura com três seções ou mais tem o índice, e cada item dele leva a um título que existe
  const indRuins = [];
  for (const lingua of ['', 'en/']) {
    for (const rota of rotas) {
      const h = fs.readFileSync(path.join(SITE, lingua, rota, 'index.html'), 'utf8');
      const ind = h.match(/<nav class="le-indice".*?<\/nav>/s), h2 = [...h.split('<nav class="le-paginas"')[0].matchAll(/<h2 id="([^"]+)"/g)].map((m) => m[1]);
      if (h2.length > 2 && !ind) { indRuins.push(`${lingua}${rota}: sem índice`); continue; }
      const itens = ind ? [...ind[0].matchAll(/href="#([^"]+)"/g)].map((m) => m[1]) : [];
      const ruim = itens.filter((i) => !h.includes(` id="${i}"`));
      if (ruim.length || (ind && h2.some((i) => !itens.includes(i)))) indRuins.push(`${lingua}${rota}: ${ruim.join(' ') || 'falta seção no índice'}`);
    }
    const spa = fs.readFileSync(path.join(SITE, lingua, 'index.html'), 'utf8');
    const novo = spa.match(/<p class="tt-novo"><a href="#([^"]+)"/);
    if (!novo || !spa.includes(` id="${novo[1]}"`)) indRuins.push(`${lingua}Início: novidade sem destino`);
    if ((spa.match(/<div class="prose" data-nosnippet>/g) || []).length !== rotas.length) indRuins.push(`${lingua}Início: páginas sem data-nosnippet`);
  }
  r.ok('índice "Nesta página" em cada página de leitura, com todas as seções; a novidade do Início leva a uma seção que existe', !indRuins.length, indRuins.slice(0, 6));
  p = await novaPagina();
  await p.evaluateOnNewDocument(() => Object.defineProperty(navigator, 'language', { get: () => 'pt-BR' }));   // o português vem primeiro para quem lê em português
  const e4 = [];
  for (const [caminho, rota, primeiro] of [['botoes/', 'uso', 'pt-BR'], ['oficial.html', 'oficial', 'pt-BR'], ['en/firmware', 'firmwares', 'en'], ['nada-disso/', '', 'pt-BR']]) {
    const resp = await p.goto(url + caminho, { waitUntil: 'domcontentloaded' });
    const m = await p.evaluate(() => ({ titulos: [...document.querySelectorAll('.e4 h1')].map((x) => x.textContent), primeiro: (document.querySelector('.e4') || {}).lang,
      talvez: [...document.querySelectorAll('.e4-talvez:not([hidden]) a')].map((a) => a.href), listas: [...document.querySelectorAll('.e4 ul')].map((u) => u.children.length) }));
    const quer = rota ? (primeiro === 'en' ? [PUBLICO + 'en/' + rota + '/', PUBLICO + rota + '/'] : [PUBLICO + rota + '/', PUBLICO + 'en/' + rota + '/']) : [];
    if (resp.status() !== 404 || m.titulos.length !== 2 || m.primeiro !== primeiro || m.talvez.join() !== quer.join() || m.listas.some((n) => n !== rotas.length)) e4.push([caminho, m]);
  }
  r.ok('endereço que não existe: página de erro nos dois idiomas, com a sugestão certa e a lista das páginas', !e4.length, e4.slice(0, 3));

  // ---------------------------------------------------------------- imprimir e PDF
  // cada página de leitura tem o botão de imprimir; o guia interativo leva à versão para imprimir; o guia completo
  // tem todas as páginas, na ordem do menu, e o PDF (testes/gerar-pdf.mjs) existe e é um PDF de verdade
  const impRuins = [];
  for (const lingua of ['', 'en/']) {
    const spa = fs.readFileSync(path.join(SITE, lingua, 'index.html'), 'utf8');
    for (const rota of rotas) {
      const h = fs.readFileSync(path.join(SITE, lingua, rota, 'index.html'), 'utf8');
      if (!h.includes('class="btn-ghost le-imprimir"')) impRuins.push(`${lingua}${rota}: sem botão`);
      if (!spa.includes(`class="prox-imprimir" href="${rota}/?imprimir"`)) impRuins.push(`${lingua}${rota}: sem link no guia interativo`);
    }
    const gc = fs.readFileSync(path.join(SITE, lingua, 'guia-completo', 'index.html'), 'utf8');
    const ordem = [...gc.matchAll(/<section class="gc-secao" id="([^"]+)"/g)].map((m) => m[1]);
    if (ordem.join() !== rotas.join()) impRuins.push(`${lingua}guia completo: ${ordem.join(' ')}`);
    if (!/<meta name="robots" content="noindex">/.test(gc)) impRuins.push(`${lingua}guia completo indexável`);
    const pdf = path.join(SITE, lingua, 'guia-dp666.pdf');
    if (!fs.existsSync(pdf)) impRuins.push(`${lingua}guia-dp666.pdf não existe (rode node testes/gerar-pdf.mjs)`);
    else if (fs.readFileSync(pdf).subarray(0, 5).toString() !== '%PDF-' || fs.statSync(pdf).size < 200000) impRuins.push(`${lingua}guia-dp666.pdf inválido`);
  }
  // "Encontrou um erro?": em cada página, uma issue nova no GitHub com o nome e o endereço da página; o selo de
  // testado nas três seções de backup e gravação
  const avisoRuins = [];
  for (const lingua of ['', 'en/']) for (const rota of rotas) {
    const h = fs.readFileSync(path.join(SITE, lingua, rota, 'index.html'), 'utf8');
    const m = h.match(/<a class="prox-erro" href="https:\/\/github\.com\/mflipe\/guia-dp666\/issues\/new\?title=([^&"]+)&amp;body=([^"]+)"/);
    if (!m || !decodeURIComponent(m[2]).includes(PUBLICO + lingua + rota + '/')) avisoRuins.push(`${lingua}${rota}`);
    const selos = (h.match(/<p class="testado">/g) || []).length;
    if (selos !== (rota === 'backup' ? 3 : 0)) avisoRuins.push(`${lingua}${rota}: ${selos} selos de testado`);
  }
  r.ok('"Encontrou um erro?" em cada página, com a página preenchida; selo de testado só nas três seções de backup e gravação', !avisoRuins.length, avisoRuins.slice(0, 6));

  r.ok('imprimir: botão em cada página de leitura, versão para imprimir no guia interativo, guia completo na ordem do menu e o PDF', !impRuins.length, impRuins.slice(0, 6));

  // paridade PT/EN, página a página: as mesmas páginas, na mesma ordem, e em cada uma a mesma estrutura (seções,
  // subseções, tabelas, links externos, itens de lista, marcas de firmware e selos)
  const estrutura = (h) => Object.fromEntries([...h.matchAll(/<article class="page" id="page-([^"]+)"([\s\S]*?)<\/article>/g)].map((m) => [m[1],
    ['<h2 id=', '<h3 id=', '<table', 'href="http', '<li', 'data-fw=', 'class="testado"'].map((t) => m[2].split(t).length - 1).join(' ')]));
  const ePt = estrutura(fs.readFileSync(path.join(SITE, 'index.html'), 'utf8')), eEn = estrutura(fs.readFileSync(path.join(SITE, 'en', 'index.html'), 'utf8'));
  const diferentes = Object.keys(ePt).filter((k) => ePt[k] !== eEn[k]).map((k) => `${k}: ${ePt[k]} × ${eEn[k]}`);
  r.ok('paridade PT/EN: as mesmas páginas e, em cada uma, as mesmas seções, tabelas, links, listas e marcas',
    Object.keys(ePt).join() === Object.keys(eEn).join() && !diferentes.length, diferentes.slice(0, 6));

  r.ok('datas: cada página com o dia em que foi conferida (ou "a verificar"), rodapé sem prévia, Atualizações com todas as páginas conferidas', !datasRuins.length, datasRuins.slice(0, 6));

  // ---------------------------------------------------------------- mapa do site
  const mapa = fs.readFileSync(path.join(SITE, 'sitemap.xml'), 'utf8');
  const locs = [...mapa.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
  r.ok(`sitemap: os dois inícios e as ${2 * rotas.length} páginas de leitura`, locs.length === 2 + 2 * rotas.length && locs.every((u) => {
    const f = path.join(SITE, u.replace(PUBLICO, ''), 'index.html');
    return fs.existsSync(f);
  }), locs.length);

  // as páginas como um buscador as lê (sem JavaScript): título, descrição, canônico, Open Graph, Twitter Card e
  // dados estruturados próprios de cada uma
  const texto = (h) => h.replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/\s+/g, ' ').trim();
  const meta = (h, re) => { const m = h.match(re); return m ? texto(m[1]) : null; };
  const ruins = [];
  for (const loc of locs) {
    const h = fs.readFileSync(path.join(SITE, loc.replace(PUBLICO, ''), 'index.html'), 'utf8');
    const inicio = loc === PUBLICO || loc === PUBLICO + 'en/';
    const app = meta(h, /<meta property="og:site_name" content="([^"]*)"/);
    const titulo = meta(h, /<title>([^<]*)<\/title>/), h1 = meta(h, /<h1[^>]*>([\s\S]*?)<\/h1>/);
    const desc = meta(h, /<meta name="description" content="([^"]*)"/);
    const falta = [];
    if (!inicio && titulo !== `${h1} — ${app}`) falta.push('título ' + titulo);
    if (!desc || desc.length < 120 || desc.length > 155) falta.push('descrição com ' + (desc || '').length);
    if (meta(h, /<link rel="canonical" href="([^"]*)"/) !== loc || meta(h, /<meta property="og:url" content="([^"]*)"/) !== loc) falta.push('canônico');
    if (!meta(h, /<meta property="og:title" content="([^"]*)"/) || meta(h, /<meta property="og:description" content="([^"]*)"/) !== desc) falta.push('og');
    if (!/^https:\/\//.test(meta(h, /<meta property="og:image" content="([^"]*)"/) || '')) falta.push('og:image');
    if (meta(h, /<meta name="twitter:card" content="([^"]*)"/) !== 'summary_large_image') falta.push('twitter');
    const ld = [...h.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)];
    let g = [];
    try { g = ld.length === 1 ? (JSON.parse(ld[0][1]))['@graph'] || [JSON.parse(ld[0][1])] : []; } catch (e) { falta.push('JSON-LD inválido'); }
    const tipos = g.map((x) => x['@type']), art = g.find((x) => x['@type'] === 'TechArticle') || {};
    const lingua = meta(h, /<html lang="([^"]*)"/);
    if (ld.length !== 1) falta.push(ld.length + ' blocos JSON-LD');
    if (!tipos.includes('WebSite') || !tipos.includes('TechArticle')) falta.push('tipos ' + tipos.join(','));
    if (art.url !== loc || art.inLanguage !== lingua || (!inicio && art.headline !== h1) || art.description !== desc) falta.push('TechArticle');
    if (art.dateModified !== undefined && !/^\d{4}-\d\d-\d\d$/.test(art.dateModified)) falta.push('data ' + art.dateModified);
    if (inicio) {
      const faq = g.find((x) => x['@type'] === 'FAQPage');
      if (!faq || !faq.mainEntity.length || !faq.mainEntity.every((q) => texto(h).includes(q.name))) falta.push('FAQPage');
    }
    if (falta.length) ruins.push(loc.replace(PUBLICO, '/') + ': ' + falta.join(', '));
  }
  r.ok(`as ${locs.length} páginas, como um buscador lê: título, descrição de 120 a 155 caracteres, canônico, Open Graph, Twitter Card e dados estruturados`, !ruins.length, ruins.slice(0, 5));

  // ---------------------------------------------------------------- offline: um servidor só para esta parte, que depois é
  // desligado (o modo offline do navegador não vale para o service worker, que tem a própria rede)
  const { servidor: srv, url: u } = await servir();
  const ctx = await b.createBrowserContext();
  p = await ctx.newPage();
  p.on('pageerror', (e) => erros.push('erro: ' + e.message));
  await p.setViewport(COMPUTADOR);
  await p.goto(u, { waitUntil: 'networkidle0' });
  r.ok('o service worker se registra e fica pronto', await esperar(p, () => navigator.serviceWorker.ready.then(() => true), null, 15000));
  await p.reload({ waitUntil: 'networkidle0' });
  r.ok('depois de recarregar, o service worker controla a página', await esperar(p, () => !!navigator.serviceWorker.controller, null, 10000));
  await p.goto(u + 'codigos/', { waitUntil: 'networkidle0' });   // visitada: fica guardada
  const prev = await p.evaluate(async (x) => { const q = await fetch(x); return { status: q.status, guardado: !!(await caches.match(x)) }; }, u + 'prototipo-teste/');
  r.ok('as prévias (prototipo-*) passam direto, sem cópia guardada', prev.status === 404 && !prev.guardado, prev);
  await sleep(500);
  srv.closeAllConnections();
  await new Promise((ok) => srv.close(ok));
  await p.goto(u + '#codigos', { waitUntil: 'domcontentloaded' });
  r.ok('sem internet, o guia abre e a página de códigos aparece', await esperar(p, () => {
    const a = document.getElementById('page-codigos'); return a && !a.hidden && document.querySelector('#tool-codigos .tool-search');
  }, null, 10000));
  await p.goto(u + 'en/', { waitUntil: 'domcontentloaded' });
  r.ok('sem internet, o guia em inglês abre (guardado na instalação)', await esperar(p, () => document.documentElement.lang === 'en' && !!document.querySelector('#page-inicio'), null, 10000));
  await p.goto(u + 'codigos/', { waitUntil: 'domcontentloaded' });
  r.ok('sem internet, a página de leitura já visitada abre', await esperar(p, () => document.querySelector('h1') && document.querySelector('h1').textContent === 'Mensagens e códigos da tela', null, 10000));
  await p.goto(u + 'mod17/', { waitUntil: 'domcontentloaded' });
  r.ok('sem internet, uma página nunca aberta cai no início do guia', await esperar(p, () => !!document.querySelector('#page-inicio'), null, 10000));
  await p.goto(u + 'en/mod17/', { waitUntil: 'domcontentloaded' });
  r.ok('sem internet, em inglês, cai no início em inglês', await esperar(p, () => document.documentElement.lang === 'en' && !!document.querySelector('#page-inicio'), null, 10000));

  r.ok('sem erros no console', !erros.length, erros.slice(0, 5));
  await b.close();
  return r.fim();
}

await sozinho(import.meta, rodar);
