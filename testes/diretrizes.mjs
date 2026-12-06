// Diretrizes de design da Apple (o HIG), nas partes que valem para um site: áreas de toque, tamanho mínimo de texto
// (também nos desenhos), texto que acompanha o tamanho escolhido no sistema, área segura, contraste aumentado, vidro
// legível só nos controles que flutuam, tema padrão que segue o aparelho, dicas (title) nos botões só de ícone,
// desenhos sem texto cortado ou encavalado, as seções ao lado do texto nas janelas largas, animações que terminam e a
// mesma barra no alto de todas as páginas. Os números vêm de accessibility.md e typography.md do HIG: no toque, 44 × 44 pt
// por controle (28 de mínimo); com mouse, 28 × 28 (20 de mínimo); texto de pelo menos 11 pt no celular e 10 no
// computador. No navegador, 1 pt do iOS e do macOS vale 1 px.
import { navegador, isolar, relatorio, sleep, sozinho, esperar, CELULAR, COMPUTADOR } from './comum.mjs';

const aberta = (x) => { const a = document.getElementById('page-' + x); return a && !a.hidden; };

// os alvos visíveis (todos, ou só os de dentro de um seletor, como o menu aberto). Ficam de fora os links e os
// botões no meio de uma frase, como fazem o HIG e o WCAG
function alvos(dentro) {
  const raiz = dentro ? document.querySelector(dentro) : document;
  const vis = (el) => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(el).visibility !== 'hidden' && !el.closest('[hidden]'); };
  const out = [];
  for (const el of raiz.querySelectorAll('a[href], button, input:not([type=hidden]), select, textarea, summary, [role=button], [role=tab], [role=option], [role=radio], [tabindex]:not([tabindex="-1"])')) {
    if (!vis(el)) continue;
    const cs = getComputedStyle(el);
    const textual = cs.display === 'inline' || (cs.display === 'inline-block' && cs.borderTopStyle === 'none' && /rgba\(0, 0, 0, 0\)|transparent/.test(cs.backgroundColor));
    if (textual) {   // um link ou um botão com cara de link, no meio de uma frase
      const bloco = el.closest('p, li, td, dd, dt, figcaption, legend');
      if (bloco && bloco.textContent.trim().length > el.textContent.trim().length + 3) continue;
    }
    const r = el.getBoundingClientRect();
    const cls = typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/)[0] : '';
    const nome = (el.getAttribute('aria-label') || el.textContent.trim() || el.getAttribute('title') || el.value || '').trim().replace(/\s+/g, ' ').slice(0, 24);
    out.push({ w: Math.round(r.width), h: Math.round(r.height), botao: el.tagName !== 'A', quem: `${el.tagName.toLowerCase()}${cls} "${nome}" ${Math.round(r.width)}x${Math.round(r.height)}` });
  }
  return out;
}

// o tamanho de cada texto visível em HTML (o texto dos desenhos em SVG acompanha o desenho, então fica de fora)
function textos(dentro) {
  const raiz = dentro ? document.querySelector(dentro) : document.body;
  const out = new Map();
  const w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) {
    const el = w.currentNode.parentElement;
    if (!w.currentNode.textContent.trim() || !el || out.has(el) || el.closest('svg, .sr-only, [hidden]')) continue;
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height || getComputedStyle(el).visibility === 'hidden') continue;
    out.set(el, parseFloat(getComputedStyle(el).fontSize));
  }
  return [...out].map(([el, f], i) => { el.dataset.medida = i; return { i, f, quem: `${el.tagName.toLowerCase()}${el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/)[0] : ''} "${el.textContent.trim().slice(0, 20)}"` }; });
}

// o tamanho, na tela, do texto dos desenhos visíveis: o corpo da letra vezes a escala do desenho
function desenhos() {
  const out = [];
  for (const s of document.querySelectorAll('svg.diagram')) {
    if (!s.getClientRects().length || s.closest('[hidden]') || getComputedStyle(s).visibility === 'hidden') continue;
    const esc = s.getBoundingClientRect().width / s.viewBox.baseVal.width;
    const id = s.querySelector('title') ? s.querySelector('title').id : '?';
    for (const t of s.querySelectorAll('text')) out.push({ f: parseFloat(getComputedStyle(t).fontSize) * esc, quem: `${id} "${t.textContent.trim().slice(0, 20)}"` });
  }
  return out;
}

// a geometria de cada desenho, nas duas versões (a larga e a estreita, mostradas à força): texto que sai do desenho,
// que passa da caixa onde está, que invade outra caixa ou que cobre outro texto
function geometria() {
  const out = [];
  for (const s of document.querySelectorAll('svg.diagram')) {
    const antes = s.style.display; s.style.display = 'block';
    const vb = s.viewBox.baseVal; const nome = s.querySelector('title') ? s.querySelector('title').id : '?';
    const textos = [...s.querySelectorAll('text')].map((t) => ({ t, b: t.getBBox(), s: t.textContent }));
    const caixas = [...s.querySelectorAll('rect.d-box, rect.d-key, rect.d-box2, rect.d-screen')].map((x) => x.getBBox());
    if (!textos.length || textos.every((x) => x.b.width === 0)) { s.style.display = antes; continue; }
    for (const x of textos) {
      const { b } = x;
      if (b.x < -0.5 || b.y < -0.5 || b.x + b.width > vb.width + 0.5 || b.y + b.height > vb.height + 0.5) out.push(`${nome}: "${x.s}" sai do desenho`);
      const ax = +x.t.getAttribute('x'), ay = +x.t.getAttribute('y');
      for (const c of caixas) {
        const dentro = ax > c.x && ax < c.x + c.width && ay > c.y && ay < c.y + c.height;
        const cruza = Math.min(b.x + b.width, c.x + c.width) - Math.max(b.x, c.x) > 0.5 && Math.min(b.y + b.height, c.y + c.height) - Math.max(b.y, c.y) > 2;
        if (dentro && (b.x < c.x - 0.5 || b.x + b.width > c.x + c.width + 0.5)) out.push(`${nome}: "${x.s}" passa da caixa`);
        else if (!dentro && cruza) out.push(`${nome}: "${x.s}" invade uma caixa`);
      }
    }
    for (let i = 0; i < textos.length; i++) for (let j = i + 1; j < textos.length; j++) {
      const a = textos[i].b, c = textos[j].b;
      if (Math.min(a.x + a.width, c.x + c.width) - Math.max(a.x, c.x) > 0.5 && Math.min(a.y + a.height, c.y + c.height) - Math.max(a.y, c.y) > 2) out.push(`${nome}: "${textos[i].s}" cobre "${textos[j].s}"`);
    }
    s.style.display = antes;
  }
  return out;
}

// os botões e links só de ícone (sem texto na tela, ou só um símbolo): cada um com a dica (title), que é também o nome
function soIcone(dentro) {
  const raiz = dentro ? document.querySelector(dentro) : document;
  const out = [];
  for (const e of raiz.querySelectorAll('button, a[href], [role=button]')) {
    const r = e.getBoundingClientRect();
    if (r.width < 2 || r.height < 2 || e.closest('[hidden]') || getComputedStyle(e).visibility === 'hidden') continue;
    if ((e.innerText || '').replace(/\s+/g, ' ').trim().length > 1) continue;
    const cls = typeof e.className === 'string' && e.className.trim() ? '.' + e.className.trim().split(/\s+/)[0] : '';
    out.push({ quem: e.tagName.toLowerCase() + cls, title: e.getAttribute('title') || '', rotulo: e.getAttribute('aria-label') });
  }
  return out;
}

// abre a categoria "Tuner: !None!" do assistente de problemas, com o "Por que acontece" aberto: é ali que fica o
// desenho da tela de abertura
async function abrirBoot(p) {
  await p.evaluate(() => { const c = [...document.querySelectorAll('.hlp-cat')].find((x) => /Tuner/.test(x.textContent)); if (c) c.click(); });
  await sleep(300);
  await p.evaluate(() => { const d = document.querySelector('.hlp-view details.hlp-why'); if (d) d.open = true; });
  await sleep(200);
}

// a cor vem como rgb() (0 a 255) ou, quando sai de color-mix(), como color(srgb …) (0 a 1)
function contraste(a, b) {
  const canais = (c) => { const n = c.match(/[\d.]+/g).slice(0, 3).map(Number); return /^color\(srgb/.test(c) ? n : n.map((x) => x / 255); };
  const lum = (c) => { const [r, g, bb] = canais(c).map((x) => (x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4)); return 0.2126 * r + 0.7152 * g + 0.0722 * bb; };
  const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m);
  return (x + 0.05) / (y + 0.05);
}

export async function rodar(url) {
  const r = relatorio('Diretrizes da Apple (HIG)');
  const b = await navegador();
  const p = await b.newPage();
  const erros = [];
  await isolar(p, erros);
  const cdp = await p.createCDPSession();
  const midia = (features) => cdp.send('Emulation.setEmulatedMedia', { features });
  const inset = (insets) => cdp.send('Emulation.setSafeAreaInsetsOverride', { insets });

  await p.setViewport(CELULAR);
  await p.goto(url, { waitUntil: 'networkidle0' });
  const rotas = await p.$$eval('article.page', (a) => a.map((x) => x.dataset.route));

  // áreas de toque e tamanho do texto, em cada página, no celular e no computador
  for (const [nome, vp, padrao, minimo, texto] of [['celular', CELULAR, 44, 28, 11], ['computador', COMPUTADOR, 28, 20, 10]]) {
    await p.setViewport(vp);
    await p.goto(url, { waitUntil: 'networkidle0' });
    const pequenos = [], abaixo = [], miudos = [], miudosDesenho = [];
    let nDesenho = 0;
    let total = 0;
    const medir = async (onde, dentro) => {
      const a = await p.evaluate(alvos, dentro);
      total += a.length;
      for (const x of a) {
        if (Math.min(x.w, x.h) < minimo) pequenos.push(`${onde}: ${x.quem}`);
        else if (Math.min(x.w, x.h) < padrao && (x.botao || nome === 'celular')) abaixo.push(`${onde}: ${x.quem}`);
      }
      for (const t of await p.evaluate(textos, dentro)) if (t.f < texto) miudos.push(`${onde}: ${t.quem} ${t.f}px`);
      const d = await p.evaluate(desenhos);
      nDesenho += d.length;
      for (const t of d) if (t.f < texto - 0.05) miudosDesenho.push(`${onde}: ${t.quem} ${t.f.toFixed(1)}px`);
    };
    for (const rota of rotas) {
      await p.goto(url + '#' + rota, { waitUntil: 'domcontentloaded' });
      await esperar(p, aberta, rota, 20000); await sleep(300);
      await medir(rota);
      if (rota === 'problemas') { await abrirBoot(p); await medir('problemas, Tuner: !None!'); }
    }
    await p.goto(url + '#uso', { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'uso', 20000);
    await p.click('#sintonia'); await sleep(500);
    await medir('menu', '.pausa');
    await p.keyboard.press('Escape'); await sleep(400);
    await p.$eval('.topo-conta .radio-btn', (x) => x.click());
    await esperar(p, () => window.radioVirtual && document.querySelector('#radio-doca').getAttribute('data-estado') === 'aberto');
    await sleep(500);
    await medir('rádio aberto', '#radio-doca');
    await p.$eval('.rv-topo [data-acao="minimizar"]', (x) => x.click()); await sleep(500);
    await medir('rádio minimizado', '#radio-doca');
    await p.evaluate(() => { const d = document.querySelector('#radio-doca [data-acao="fechar"]'); if (d) d.click(); });
    const quantos = [...new Set(pequenos)];
    r.ok(`${nome}: nenhum dos ${total} alvos abaixo de ${minimo} px (o mínimo do HIG)`, !quantos.length, quantos.slice(0, 8));
    const comuns = [...new Set(abaixo)];
    r.ok(`${nome}: ${nome === 'celular' ? 'todos os alvos' : 'todos os botões'} com pelo menos ${padrao} × ${padrao} px (o padrão do HIG)`, !comuns.length, comuns.slice(0, 8));
    const m = [...new Set(miudos)];
    r.ok(`${nome}: nenhum texto abaixo de ${texto} px`, !m.length, m.slice(0, 8));
    const md = [...new Set(miudosDesenho)];
    r.ok(`${nome}: o texto dos desenhos também com pelo menos ${texto} px (${nDesenho} textos)`, nDesenho > 0 && !md.length, md.slice(0, 8));
  }

  // os desenhos, nas versões larga e estreita, em português e em inglês: nenhum texto sai do desenho, passa da caixa
  // ou cobre outro
  await p.setViewport(COMPUTADOR);
  const tortos = [];
  let nDesenhos = 0;
  for (const lingua of ['', 'en/']) {
    for (const rota of ['hardware', 'backup', 'brasil', 'computador', 'problemas']) {
      await p.goto(url + lingua + '#' + rota, { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, rota, 20000); await sleep(200);
      if (rota === 'problemas') await abrirBoot(p);
      nDesenhos += await p.$$eval('article.page:not([hidden]) svg.diagram, .hlp-view svg.diagram', (x) => x.length);
      tortos.push(...(await p.evaluate(geometria)).map((x) => (lingua || 'pt/') + x));
    }
  }
  r.ok(`desenhos sem texto cortado, fora da caixa ou encavalado, nos dois idiomas (${nDesenhos} desenhos)`, nDesenhos >= 28 && !tortos.length, [...new Set(tortos)].slice(0, 8));

  // o texto acompanha o tamanho escolhido no sistema (os rem crescem; nada fica preso em px) e cabe sem cortes, em 200%
  // e em 310%, perto do maior tamanho de acessibilidade do iPhone (53 pt sobre os 17 pt do padrão), em todas as páginas
  await p.setViewport(CELULAR);
  await p.goto(url, { waitUntil: 'networkidle0' });
  const presos = [], cortados = { '200%': [], '310%': [] };
  const todasRotas = await p.$$eval('article.page', (a) => a.map((x) => x.dataset.route));
  for (const rota of todasRotas) {
    await p.goto(url + '#' + rota, { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, rota, 20000); await sleep(300);
    const antes = await p.evaluate(textos);
    for (const tamanho of ['200%', '310%']) {
      const depois = await p.evaluate((tamanho) => {
        document.documentElement.style.fontSize = tamanho;
        const tam = [...document.querySelectorAll('[data-medida]')].map((el) => [+el.dataset.medida, parseFloat(getComputedStyle(el).fontSize)]);
        // os rótulos da placa em 3D acompanham o desenho e ficam presos a ele, de propósito
        const corte = [...document.querySelectorAll('body *')].filter((el) => !el.closest('[hidden], .sr-only, svg, .pl-labels') && el.clientWidth > 1 && getComputedStyle(el).clipPath === 'none' &&
          el.scrollWidth > el.clientWidth + 2 && /hidden|clip/.test(getComputedStyle(el).overflowX) && el.textContent.trim() && !el.querySelector('canvas, svg, table, pre'))
          .map((el) => el.tagName.toLowerCase() + (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/)[0] : ''));
        const larga = document.documentElement.scrollWidth > innerWidth + 1;
        document.documentElement.style.fontSize = '';
        return { tam, corte, larga };
      }, tamanho);
      if (tamanho === '200%') {
        const mapa = new Map(depois.tam);
        for (const t of antes) if (mapa.has(t.i) && mapa.get(t.i) < t.f * 1.9) presos.push(`${rota}: ${t.quem} ${t.f}px → ${mapa.get(t.i)}px`);
      }
      cortados[tamanho].push(...depois.corte.map((x) => `${rota}: ${x}`));
      if (depois.larga) cortados[tamanho].push(`${rota}: rolagem lateral`);
    }
    await p.evaluate(() => document.querySelectorAll('[data-medida]').forEach((el) => delete el.dataset.medida));
  }
  r.ok('o texto acompanha o tamanho escolhido no sistema (nada fica preso em px)', !presos.length, [...new Set(presos)].slice(0, 8));
  for (const tamanho of ['200%', '310%']) {
    r.ok(`com o texto em ${tamanho}, nada é cortado e não aparece rolagem lateral, em todas as páginas`, !cortados[tamanho].length, [...new Set(cortados[tamanho])].slice(0, 8));
  }

  // área segura: o botão de sintonia, o menu e o rádio ficam livres da barra de gestos e do recorte da câmera
  const vps = await p.evaluate(async (u) => {
    const ler = async (x) => (await (await fetch(x)).text()).match(/<meta name="viewport" content="([^"]*)"/)[1];
    return [await ler(u), await ler(u + 'en/'), await ler(u + 'uso/')];
  }, url);
  r.ok('o viewport cobre a tela inteira (viewport-fit=cover), no guia e nas páginas de leitura', vps.every((v) => v.includes('viewport-fit=cover')), vps);
  await inset({ top: 0, bottom: 34, left: 0, right: 0 });
  await p.goto(url + '#uso', { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'uso', 20000); await sleep(300);
  const sin = await p.$eval('#sintonia', (s) => innerHeight - s.getBoundingClientRect().bottom);
  await p.click('#sintonia'); await sleep(500);
  const folha = await p.$eval('.pausa-folha', (f) => getComputedStyle(f).paddingBottom);
  await p.keyboard.press('Escape'); await sleep(400);
  await p.$eval('.topo-conta .radio-btn', (x) => x.click());
  await esperar(p, () => window.radioVirtual && document.querySelector('#radio-doca').getAttribute('data-estado') === 'aberto'); await sleep(400);
  await p.$eval('.rv-topo [data-acao="minimizar"]', (x) => x.click()); await sleep(500);
  const mini = await p.$eval('#radio-doca', (d) => innerHeight - d.getBoundingClientRect().bottom);
  await p.evaluate(() => { const d = document.querySelector('#radio-doca [data-acao="fechar"]'); if (d) d.click(); });
  r.ok('com a barra de gestos (34 px), o botão de sintonia sobe junto', sin >= 34 + 18 - 1, `${sin}px da borda`);
  r.ok('o menu aberto reserva a barra de gestos', folha === '34px', folha);
  r.ok('o rádio minimizado fica acima do botão de sintonia', mini >= 34 + 86 - 1, `${mini}px da borda`);
  await inset({ top: 0, bottom: 21, left: 47, right: 47 });
  await p.setViewport({ width: 844, height: 390, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
  await p.goto(url + '#uso', { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'uso', 20000); await sleep(300);
  const deitado = await p.evaluate(() => ({ corpo: getComputedStyle(document.body).paddingLeft, sin: innerWidth - document.getElementById('sintonia').getBoundingClientRect().right }));
  r.ok('deitado, o texto e o botão desviam do recorte da câmera', deitado.corpo === '47px' && deitado.sin >= 47 + 16 - 1, deitado);
  // em pé, com a ilha da câmera (47 px no alto): a barra do alto do guia e a das páginas de leitura ficam abaixo dela,
  // sem somar a área segura duas vezes
  await inset({ top: 47, bottom: 34, left: 0, right: 0 });
  await p.setViewport(CELULAR);
  await p.goto(url + '#uso', { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'uso', 20000); await sleep(300);
  const topoGuia = await p.$eval('.topo-conta', (t) => t.getBoundingClientRect().top);
  await p.goto(url + 'uso/', { waitUntil: 'domcontentloaded' }); await sleep(300);
  const topoLeitura = await p.evaluate(() => ({ barra: document.querySelector('.le-topo-in').getBoundingClientRect().top,
    corpo: getComputedStyle(document.body).paddingTop }));
  r.ok('com a ilha da câmera (47 px), a barra do alto do guia e a das páginas de leitura ficam abaixo dela, sem somar duas vezes',
    topoGuia >= 47 && topoLeitura.barra >= 47 && topoLeitura.barra <= 47 + 24 && topoLeitura.corpo === '0px', { topoGuia, ...topoLeitura });
  await inset({ top: 0, bottom: 0, left: 0, right: 0 });
  await p.setViewport(CELULAR);

  // os controles do rádio, na visualização simples e no 3D, a 390 px: cada tecla e o botão de girar com 44 × 44, e
  // as teclas pequenas com texto de pelo menos 0,8 rem
  await p.goto(url + '#uso', { waitUntil: 'networkidle0' }); await esperar(p, aberta, 'uso', 20000); await sleep(400);
  await p.evaluate(() => { const b = [...document.querySelectorAll('#tool-botoes .seg button')].find((x) => x.dataset.v === '2d'); if (b) b.click(); });
  await sleep(400);
  const simples = await p.evaluate(() => {
    const raiz = parseFloat(getComputedStyle(document.documentElement).fontSize);
    return [...document.querySelectorAll('#tool-botoes .sim-key, #tool-botoes .sim-rot')].filter((k) => k.getClientRects().length).map((k) => {
      const r = k.getBoundingClientRect();
      return { quem: k.className + ' "' + k.textContent.trim().slice(0, 12) + '"', w: r.width, h: r.height, rem: parseFloat(getComputedStyle(k).fontSize) / raiz };
    });
  });
  const teclasRuins = simples.filter((k) => k.w < 44 - 0.5 || k.h < 44 - 0.5 || (/small/.test(k.quem) && k.rem < 0.8 - 0.001));
  r.ok(`controles do rádio, visualização simples a 390 px: as ${simples.length} teclas com 44 × 44 e as pequenas com 0,8 rem ou mais`, simples.length >= 6 && !teclasRuins.length, teclasRuins.slice(0, 6));
  await p.evaluate(() => { const b = [...document.querySelectorAll('#tool-botoes .seg button')].find((x) => x.dataset.v === '3d'); if (b) b.click(); });
  await p.evaluate(() => localStorage.removeItem('dp666.botoes.vista'));

  // toque: nada do retângulo cinza do iOS; o controle tocado fica mais claro enquanto o dedo está nele
  await p.goto(url + '#codigos', { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'codigos', 20000); await sleep(300);
  const alvo = await p.$('#page-codigos .prox-volta a');
  await alvo.scrollIntoView();
  const caixa = await alvo.boundingBox();
  await p.mouse.move(caixa.x + caixa.width / 2, caixa.y + caixa.height / 2); await p.mouse.down();
  const tocar = await p.evaluate(() => ({ realce: getComputedStyle(document.documentElement).webkitTapHighlightColor,
    tocado: getComputedStyle(document.querySelector('#page-codigos .prox-volta a')).opacity }));
  await p.mouse.up();
  r.ok('toque: sem o realce cinza do iOS, e o controle tocado mostra que foi tocado', /rgba\(0, 0, 0, 0\)|transparent/.test(tocar.realce) && +tocar.tocado < 1, tocar);

  // contraste aumentado: texto secundário com 7:1 e linhas com 3:1 contra o fundo. No Automático, com o aparelho no claro
  // e no escuro; depois, em cada tema que dá para escolher no menu (o Claro, o Escuro e os do rádio)
  const medidas = [];
  const medir = () => p.evaluate(() => {
    const s = document.createElement('span'); s.textContent = 'x'; document.body.append(s);
    const pega = (v) => { s.style.color = `var(${v})`; return getComputedStyle(s).color; };
    const fundo = pega('--bg'), mudo = pega('--muted'), linha = pega('--rule'); s.remove();
    return { fundo, mudo, linha };
  });
  for (const t of ['claro', 'escuro']) {
    for (const [modo, f] of [['normal', 'no-preference'], ['mais', 'more']]) {
      await midia([{ name: 'prefers-color-scheme', value: t === 'escuro' ? 'dark' : 'light' }, { name: 'prefers-contrast', value: f }]);
      await p.goto(url + '#uso', { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'uso', 20000);
      const c = await medir();
      medidas.push({ t: 'automático/' + t, modo, mudo: contraste(c.mudo, c.fundo), linha: contraste(c.linha, c.fundo) });
    }
  }
  const escolhas = await p.$$eval('#tema-dlg input[name="tema"]', (x) => x.map((i) => i.value).filter((v) => v !== 'auto'));
  await midia([{ name: 'prefers-contrast', value: 'more' }]);
  for (const t of escolhas) {
    await p.evaluate((x) => window.dp666Tema(x), t);
    const c = await medir();
    medidas.push({ t, modo: 'mais', mudo: contraste(c.mudo, c.fundo), linha: contraste(c.linha, c.fundo) });
  }
  await p.evaluate(() => window.dp666Tema(''));
  await midia([]);
  const mais = medidas.filter((m) => m.modo === 'mais');
  const fracos = mais.filter((m) => m.mudo < 7 || m.linha < 3);
  r.ok(`com "Aumentar contraste", texto secundário passa de 7:1 e linhas de 3:1, em todos os temas (${mais.length} medidas)`,
    escolhas.length >= 19 && !fracos.length, (fracos.length ? fracos : medidas.filter((m) => m.t.startsWith('automático'))).map((m) => `${m.t}/${m.modo}: texto ${m.mudo.toFixed(1)}:1, linha ${m.linha.toFixed(1)}:1`));

  // o vidro (vidro.py) fica só nos controles que flutuam sobre o conteúdo. Nele, o texto passa de 4,5:1 mesmo com preto
  // ou branco puro atrás, em todos os temas, porque o Safari não informa "Reduzir transparência". O resto não tem
  // desfoque. Com "Reduzir transparência", no menu ou no aparelho, o vidro fica sólido, e a escolha do menu é lembrada
  await p.setViewport(COMPUTADOR);
  const VIDRO = ['.sintonia', '.cartao', '.rv-mini', '.le-topo', '.f3-girar', '.p3-hold', '.borda-rolagem'];
  const TEXTOS = { '.sintonia': ['.sin-rot'], '.cartao': ['.cartao-t', '.cartao-n'], '.rv-mini': ['.rv-mini-t strong', '.rv-mini-t span', '.rv-ico'],
    '.f3-girar': [''], '.p3-hold': ['.p3-hold > span'], '.le-topo': ['.le-marca'] };
  const borrados = async () => p.evaluate((ok) => [...document.querySelectorAll('*')]
    .filter((e) => { const v = getComputedStyle(e).backdropFilter; return v && v !== 'none' && !ok.some((x) => e.matches(x)); })
    .map((e) => e.tagName.toLowerCase() + (typeof e.className === 'string' && e.className ? '.' + e.className.split(' ')[0] : '')), VIDRO);
  // o fundo do vidro (com a transparência), o desfoque e as cores do texto que fica direto sobre ele
  const vidros = async (quais) => p.evaluate((quais, TEXTOS) => quais.map((sel) => {
    const v = document.querySelector(sel); if (!v) return null;
    const cs = getComputedStyle(v);
    const cores = TEXTOS[sel].map((t) => { const e = t ? v.querySelector(t) || document.querySelector(t) : v; return e ? getComputedStyle(e).color : null; }).filter(Boolean);
    return { sel, fundo: cs.backgroundColor, desfoque: cs.backdropFilter, cores };
  }).filter(Boolean), quais, TEXTOS);
  const cor = (c) => {   // [r, g, b] de 0 a 1 e a transparência
    const n = c.match(/[\d.]+/g).map(Number), srgb = /^color\(srgb/.test(c);
    const rgb = srgb ? n.slice(0, 3) : n.slice(0, 3).map((x) => x / 255);
    return { rgb, a: n.length > 3 ? n[3] : 1 };
  };
  const lumL = (rgb) => { const [r, g, b] = rgb.map((x) => (x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4)); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const pior = (v) => {   // o pior contraste do texto com o vidro sobre preto e sobre branco
    const f = cor(v.fundo); let m = 99;
    for (const atras of [0, 1]) {
      const ef = f.rgb.map((x) => f.a * x + (1 - f.a) * atras);
      for (const c of v.cores) { const [x, y] = [lumL(cor(c).rgb), lumL(ef)].sort((a, b) => b - a); m = Math.min(m, (x + 0.05) / (y + 0.05)); }
    }
    return { alfa: f.a, contraste: m };
  };
  // sem transições durante as medidas: no meio de uma, a cor ainda é a do tema anterior
  const parado = () => p.evaluate(() => { const st = document.createElement('style'); st.id = 'sem-transicao'; st.textContent = '*, *::before, *::after { transition: none !important; animation: none !important; }'; document.head.append(st); });
  await p.goto(url + '#uso', { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'uso', 20000); await sleep(300);
  await parado();
  const vidroFraco = [];
  let medidos = 0;
  for (const t of ['', ...escolhas]) {
    await p.evaluate((x) => window.dp666Tema(x), t);
    for (const v of await vidros(['.sintonia', '.cartao', '.rv-mini', '.f3-girar', '.p3-hold'])) {
      const q = pior(v); medidos++;
      if (q.alfa < 0.79 || q.contraste < 4.5 || v.desfoque === 'none') vidroFraco.push(`${t || 'automático'} ${v.sel}: ${Math.round(q.alfa * 100)}% de tinta, ${q.contraste.toFixed(2)}:1, desfoque ${v.desfoque}`);
    }
  }
  await p.evaluate(() => window.dp666Tema(''));
  const desfoques = await borrados();
  await p.click('#sintonia'); await sleep(500);
  desfoques.push(...await borrados());
  // "Reduzir transparência" no menu: o vidro fica sólido, a escolha é lembrada e some quando desligada
  await p.click('.pausa-conta .vidro-btn'); await sleep(200);
  const menu = await p.evaluate(() => ({ classe: document.documentElement.classList.contains('sem-vidro'), botao: document.querySelector('.pausa-conta .vidro-btn').getAttribute('aria-pressed') }));
  await p.keyboard.press('Escape'); await sleep(300);
  await p.reload({ waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'uso', 20000); await sleep(200);
  await parado();
  const solido = (lista) => lista.every((v) => cor(v.fundo).a === 1 && v.desfoque === 'none');
  const semVidro = { lembrado: await p.evaluate(() => document.documentElement.classList.contains('sem-vidro')),
    botao: await p.$eval('.pausa-conta .vidro-btn', (b) => b.getAttribute('aria-pressed')), solidos: solido(await vidros(['.sintonia', '.cartao', '.rv-mini', '.f3-girar'])) };
  await p.click('#sintonia'); await sleep(400);
  await p.click('.pausa-conta .vidro-btn'); await sleep(200);
  semVidro.desligado = await p.evaluate(() => !document.documentElement.classList.contains('sem-vidro') && localStorage.getItem('dp666.semVidro') === 'false');
  await p.keyboard.press('Escape'); await sleep(300);
  // "Reduzir transparência" no aparelho, onde o navegador informa (Chrome e Edge)
  await midia([{ name: 'prefers-reduced-transparency', value: 'reduce' }]);
  const aparelho = solido(await vidros(['.sintonia', '.cartao', '.rv-mini', '.f3-girar']));
  await midia([]);
  // a barra das páginas de leitura, no Claro, no Escuro e num tema do rádio
  for (const t of ['"claro"', '"escuro"', JSON.stringify(escolhas.find((x) => x.startsWith('radio-')))]) {
    await p.evaluate((x) => localStorage.setItem('dp666.tema', x), t);
    await p.goto(url + 'uso/', { waitUntil: 'networkidle0' });
    for (const v of await vidros(['.le-topo'])) {
      const q = pior(v); medidos++;
      if (q.alfa < 0.79 || q.contraste < 4.5 || v.desfoque === 'none') vidroFraco.push(`leitura ${t} ${v.sel}: ${Math.round(q.alfa * 100)}% de tinta, ${q.contraste.toFixed(2)}:1`);
    }
    desfoques.push(...await borrados());
  }
  await p.evaluate(() => localStorage.removeItem('dp666.tema'));
  const lente = await p.evaluate(() => document.documentElement.classList.contains('lente') && !!document.getElementById('lente'));
  r.ok(`vidro só nos controles que flutuam, com o texto acima de 4,5:1 sobre preto ou branco em todos os temas (${medidos} medidas), e lente no Chrome`,
    medidos >= 80 && !vidroFraco.length && !desfoques.length && lente, { vidroFraco: vidroFraco.slice(0, 6), desfoques: [...new Set(desfoques)], lente });
  r.ok('"Reduzir transparência", no menu ou no aparelho, deixa o vidro sólido; a escolha do menu é lembrada',
    menu.classe && menu.botao === 'true' && semVidro.lembrado && semVidro.botao === 'true' && semVidro.solidos && semVidro.desligado && aparelho, { menu, semVidro, aparelho });

  // sem escolha, o tema é o Automático, que segue o claro e o escuro do aparelho (HIG: dark-mode.md). O botão do tema
  // fica só no rodapé do menu; o tema escolhido ali vale na hora, é lembrado e já vem aplicado na próxima visita
  const fundo = () => p.evaluate(() => { const s = document.createElement('span'); s.style.color = 'var(--bg)'; document.body.append(s); const c = getComputedStyle(s).color; s.remove(); return c; });
  await p.goto(url, { waitUntil: 'networkidle0' });
  await p.evaluate(() => localStorage.removeItem('dp666.tema'));
  await midia([{ name: 'prefers-color-scheme', value: 'light' }]);
  await p.reload({ waitUntil: 'networkidle0' });
  await p.goto(url + '#uso', { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'uso', 20000);
  const auto = { claro: await fundo(), atributo: await p.evaluate(() => document.documentElement.getAttribute('data-theme')) };
  await midia([{ name: 'prefers-color-scheme', value: 'dark' }]);
  auto.escuro = await fundo();
  await midia([{ name: 'prefers-color-scheme', value: 'light' }]);
  const botoes = await p.evaluate(() => [...document.querySelectorAll('.tema-btn')].map((b) => (b.closest('.pausa-conta') ? 'menu' : 'fora')));
  await p.click('#sintonia'); await sleep(500);
  await p.click('.pausa-conta .tema-btn'); await sleep(400);
  const escolhido = await p.$$eval('#tema-dlg input[name="tema"]', (x) => x.map((i) => i.value).find((v) => v.startsWith('radio-')));
  await p.click(`#tema-dlg input[value="${escolhido}"]`); await sleep(200);
  const naHora = await p.evaluate(() => document.documentElement.getAttribute('data-theme'));
  await p.click('#tema-dlg .btn-solid'); await sleep(200);
  await p.keyboard.press('Escape'); await sleep(300);
  await p.reload({ waitUntil: 'domcontentloaded' });
  const lembrado = { tema: await p.evaluate(() => document.documentElement.getAttribute('data-theme')), fundo: await fundo(),
    botao: await p.$eval('.pausa-conta .tema-btn', (b) => b.getAttribute('aria-label')) };
  await p.evaluate(() => { localStorage.removeItem('dp666.tema'); window.dp666Tema(''); });
  await midia([]);
  r.ok('sem escolha, o tema segue o claro e o escuro do aparelho; o tema escolhido no menu vale na hora e é lembrado',
    auto.claro === 'rgb(238, 241, 245)' && auto.escuro === 'rgb(14, 19, 29)' && auto.atributo === null && botoes.join(' ') === 'menu'
      && naHora === escolhido && lembrado.tema === escolhido && lembrado.fundo !== auto.claro && /: \S/.test(lembrado.botao),
    { auto, botoes, escolhido, naHora, lembrado });

  // dicas nos botões só de ícone (HIG para macOS: help tags): cada um com title, que é também o nome, sem aria-label
  // diferente (com os dois, o VoiceOver leria o nome e repetiria a dica)
  const icones = [];
  await p.goto(url, { waitUntil: 'networkidle0' });
  icones.push(...(await p.evaluate(soIcone)).map((x) => ({ ...x, onde: 'título' })));
  await p.goto(url + '#hardware', { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'hardware', 20000); await sleep(300);
  icones.push(...(await p.evaluate(soIcone)).map((x) => ({ ...x, onde: 'página' })));
  await p.click('#sintonia'); await sleep(500);
  icones.push(...(await p.evaluate(soIcone, '.pausa')).map((x) => ({ ...x, onde: 'menu' })));
  await p.keyboard.press('Escape'); await sleep(300);
  await p.$eval('.topo-conta .radio-btn', (x) => x.click());
  await esperar(p, () => window.radioVirtual && document.querySelector('#radio-doca').getAttribute('data-estado') === 'aberto');
  await sleep(500);
  icones.push(...(await p.evaluate(soIcone, '#radio-doca')).map((x) => ({ ...x, onde: 'rádio aberto' })));
  await p.$eval('.rv-topo [data-acao="minimizar"]', (x) => x.click()); await sleep(500);
  icones.push(...(await p.evaluate(soIcone, '#radio-doca')).map((x) => ({ ...x, onde: 'rádio minimizado' })));
  await p.evaluate(() => { const d = document.querySelector('#radio-doca [data-acao="fechar"]'); if (d) d.click(); });
  const semDica = icones.filter((x) => !x.title || (x.rotulo !== null && x.rotulo !== x.title)).map((x) => `${x.onde}: ${x.quem} title="${x.title}" aria-label="${x.rotulo}"`);
  r.ok(`botões só de ícone com a dica (title) como nome (${icones.length} conferidos)`, icones.length >= 8 && !semDica.length, semDica.slice(0, 8));

  // as animações terminam: nada se repete para sempre (o HIG pede movimento breve e com propósito)
  await p.setViewport(CELULAR);
  await p.goto(url, { waitUntil: 'networkidle0' }); await sleep(600);
  const sem = async () => p.evaluate(() => document.getAnimations().filter((a) => a.effect && a.effect.getComputedTiming().iterations === Infinity)
    .map((a) => (a.animationName || 'js') + '@' + (a.effect.target && typeof a.effect.target.className === 'string' ? a.effect.target.className : '?')));
  const infinitas = await sem();
  await p.goto(url + '#uso', { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'uso', 20000);
  await p.click('#sintonia'); await sleep(500);
  infinitas.push(...await sem());
  await p.keyboard.press('Escape'); await sleep(300);
  r.ok('nenhuma animação se repete para sempre', !infinitas.length, infinitas.slice(0, 6));

  // a mesma barra no alto de todas as páginas, também no Início, nos dois idiomas e em qualquer tela: o idioma, o rádio
  // virtual, a busca e "Seu rádio", nessa ordem. O tema fica no menu. As páginas de leitura usam o mesmo seletor de idioma
  const barras = [];
  for (const [lingua, tela] of [['', COMPUTADOR], ['en/', CELULAR]]) {
    await p.setViewport(tela);
    for (const rota of ['inicio', 'uso', 'hardware', 'problemas']) {
      await p.goto(url + lingua + (rota === 'inicio' ? '' : '#' + rota), { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, rota, 20000); await sleep(150);
      barras.push(await p.evaluate((x) => {
        const visiveis = [...document.querySelectorAll('.topo-conta')].filter((b) => b.getClientRects().length);
        const b = visiveis[0];
        return { rota: x, quantas: visiveis.length, itens: b ? [...b.children].map((c) => c.className.split(' ')[0]).join(' ') : '',
          seletor: b && b.querySelector('.lang') ? b.querySelector('.lang').textContent : '' };
      }, lingua + rota));
    }
  }
  await p.setViewport(COMPUTADOR);
  const rodape = await p.evaluate(() => ({ idioma: !!document.querySelector('.pausa-conta .lang'), tema: !!document.querySelector('.pausa-conta .tema-btn'), radio: !!document.querySelector('.pausa-conta .radio-btn') }));
  await p.goto(url + 'uso/', { waitUntil: 'domcontentloaded' });
  const leitura = await p.evaluate(() => { const l = document.querySelector('.le-topo .lang'); return l ? { texto: l.textContent, atual: l.querySelector('[aria-current]').textContent } : null; });
  const fora = barras.filter((x) => x.quantas !== 1 || x.itens !== 'lang radio-btn topo-busca profile-chip' || x.seletor !== 'PTEN');
  r.ok('a mesma barra no alto de todas as páginas, também no Início: idioma, rádio virtual, busca e "Seu rádio"; o tema fica no menu',
    !fora.length && rodape.idioma && rodape.tema && rodape.radio && leitura && leitura.texto === 'PTEN' && leitura.atual === 'PT', { fora, rodape, leitura });

  // nas janelas largas, a lista das seções fica ao lado do texto (HIG para macOS e iPadOS: sidebar), com a seção em
  // leitura marcada; o toque numa seção rola até ela e leva o foco junto. Some na tela de título e nas janelas estreitas
  await p.setViewport(COMPUTADOR);
  await p.goto(url + '#hardware', { waitUntil: 'networkidle0' }); await esperar(p, aberta, 'hardware', 20000); await sleep(800);
  const ladoInfo = async () => p.evaluate(() => {
    const l = document.getElementById('lado');
    const links = [...l.querySelectorAll('a')];
    return { visivel: !l.hidden && l.getClientRects().length > 0, n: links.length, atual: links.findIndex((a) => a.getAttribute('aria-current') === 'location'),
      secoes: JSON.parse(document.querySelector('article.page:not([hidden])').dataset.toc || '[]').length };
  });
  const lado0 = await ladoInfo();
  // vai à quarta seção pelo endereço, como um link de fora: o guia rola até ela e a segura no lugar enquanto a página
  // termina de montar (a placa em 3D, no alto, ainda pode mudar de altura)
  await p.evaluate(() => { location.hash = JSON.parse(document.querySelector('article.page:not([hidden])').dataset.toc)[3][0]; });
  await sleep(1500);
  const lado1 = await ladoInfo();
  await p.evaluate(() => document.querySelectorAll('#lado a')[5].click());
  await sleep(1500);
  const clique = await p.evaluate(() => {
    const id = JSON.parse(document.querySelector('article.page:not([hidden])').dataset.toc)[5][0], h = document.getElementById(id);
    return { topo: Math.round(h.getBoundingClientRect().top), foco: document.activeElement === h, hash: decodeURIComponent(location.hash.slice(1)) === id };
  });
  await p.goto(url, { waitUntil: 'networkidle0' }); await sleep(300);
  const noTitulo = await p.evaluate(() => { const l = document.getElementById('lado'); return !l.hidden && l.getClientRects().length > 0; });
  await p.setViewport({ width: 1280, height: 800, deviceScaleFactor: 1 });
  await p.goto(url + '#hardware', { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'hardware', 20000); await sleep(300);
  const estreita = await p.evaluate(() => document.getElementById('lado').getClientRects().length > 0);
  // num iPad deitado (toque, 1366 px), cada seção com 44 px de altura
  await p.setViewport({ width: 1366, height: 1024, deviceScaleFactor: 1, isMobile: true, hasTouch: true });
  await p.goto(url + '#hardware', { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'hardware', 20000); await sleep(300);
  const toque = await p.evaluate(() => [...document.querySelectorAll('#lado a')].map((a) => Math.round(a.getBoundingClientRect().height)));
  await p.setViewport(COMPUTADOR);
  r.ok('na janela larga, as seções ficam ao lado do texto, com a seção em leitura marcada; o toque rola até ela e leva o foco',
    lado0.visivel && lado0.n === lado0.secoes && lado0.n >= 2 && lado1.atual === 3 && clique.topo >= -2 && clique.topo < 200 && clique.foco && clique.hash
      && !noTitulo && !estreita && toque.length > 0 && Math.min(...toque) >= 44,
    { lado0, lado1, clique, noTitulo, estreita, toque: Math.min(...toque) });

  r.ok('sem erros no console', !erros.length, erros.slice(0, 5));
  await b.close();
  return r.fim();
}

await sozinho(import.meta, rodar);
