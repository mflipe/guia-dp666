// Diretrizes de design da Apple (o HIG), nas partes que valem para um site: áreas de toque, tamanho mínimo de texto,
// texto que acompanha o tamanho escolhido no sistema, área segura, contraste aumentado, transparência reduzida,
// animações que terminam e poucos controles no alto das páginas. Os números vêm de accessibility.md e typography.md
// do HIG: no toque, 44 × 44 pt por controle (28 de mínimo); com mouse, 28 × 28 (20 de mínimo); texto de pelo menos
// 11 pt no celular e 10 no computador. No navegador, 1 pt do iOS e do macOS vale 1 px.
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
    const nome = (el.getAttribute('aria-label') || el.textContent || el.value || '').trim().replace(/\s+/g, ' ').slice(0, 24);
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

function contraste(a, b) {
  const lum = (c) => { const [r, g, bb] = c.match(/[\d.]+/g).slice(0, 3).map((x) => +x / 255).map((x) => (x <= 0.03928 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4)); return 0.2126 * r + 0.7152 * g + 0.0722 * bb; };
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
    const pequenos = [], abaixo = [], miudos = [];
    let total = 0;
    const medir = async (onde, dentro) => {
      const a = await p.evaluate(alvos, dentro);
      total += a.length;
      for (const x of a) {
        if (Math.min(x.w, x.h) < minimo) pequenos.push(`${onde}: ${x.quem}`);
        else if (Math.min(x.w, x.h) < padrao && (x.botao || nome === 'celular')) abaixo.push(`${onde}: ${x.quem}`);
      }
      for (const t of await p.evaluate(textos, dentro)) if (t.f < texto) miudos.push(`${onde}: ${t.quem} ${t.f}px`);
    };
    for (const rota of rotas) {
      await p.goto(url + '#' + rota, { waitUntil: 'domcontentloaded' });
      await esperar(p, aberta, rota, 20000); await sleep(300);
      await medir(rota);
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
  }

  // o texto acompanha o tamanho escolhido no sistema (os rem crescem; nada fica preso em px) e cabe sem cortes
  await p.setViewport(CELULAR);
  await p.goto(url, { waitUntil: 'networkidle0' });
  const presos = [], cortados = [];
  for (const rota of ['inicio', 'uso', 'ajustes', 'codigos', 'problemas', 'computador']) {
    await p.goto(url + '#' + rota, { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, rota, 20000); await sleep(300);
    const antes = await p.evaluate(textos);
    const depois = await p.evaluate(() => {
      document.documentElement.style.fontSize = '200%';
      const tam = [...document.querySelectorAll('[data-medida]')].map((el) => [+el.dataset.medida, parseFloat(getComputedStyle(el).fontSize)]);
      const corte = [...document.querySelectorAll('body *')].filter((el) => !el.closest('[hidden], .sr-only, svg') && el.clientWidth > 1 && getComputedStyle(el).clipPath === 'none' &&
        el.scrollWidth > el.clientWidth + 2 && /hidden|clip/.test(getComputedStyle(el).overflowX) && el.textContent.trim() && !el.querySelector('canvas, svg, table, pre'))
        .map((el) => el.tagName.toLowerCase() + (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/)[0] : ''));
      const larga = document.documentElement.scrollWidth > innerWidth + 1;
      document.documentElement.style.fontSize = '';
      document.querySelectorAll('[data-medida]').forEach((el) => delete el.dataset.medida);
      return { tam, corte, larga };
    });
    const mapa = new Map(depois.tam);
    for (const t of antes) if (mapa.has(t.i) && mapa.get(t.i) < t.f * 1.9) presos.push(`${rota}: ${t.quem} ${t.f}px → ${mapa.get(t.i)}px`);
    cortados.push(...depois.corte.map((x) => `${rota}: ${x}`));
    if (depois.larga) cortados.push(`${rota}: rolagem lateral`);
  }
  r.ok('o texto acompanha o tamanho escolhido no sistema (nada fica preso em px)', !presos.length, [...new Set(presos)].slice(0, 8));
  r.ok('com o texto em 200%, nada é cortado e não aparece rolagem lateral', !cortados.length, [...new Set(cortados)].slice(0, 8));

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
  await inset({ top: 0, bottom: 0, left: 0, right: 0 });
  await p.setViewport(CELULAR);

  // contraste aumentado: texto secundário com 7:1 e linhas com 3:1 contra o fundo, nos dois temas
  const medidas = [];
  for (const t of ['claro', 'escuro']) {
    await p.goto(url, { waitUntil: 'networkidle0' });
    await p.evaluate((x) => localStorage.setItem('dp666.tema', x), t);
    for (const [modo, f] of [['normal', 'no-preference'], ['mais', 'more']]) {
      await midia([{ name: 'prefers-contrast', value: f }]);
      await p.goto(url + '#uso', { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'uso', 20000);
      const c = await p.evaluate(() => {
        const s = document.createElement('span'); s.textContent = 'x'; document.body.append(s);
        const pega = (v) => { s.style.color = `var(${v})`; return getComputedStyle(s).color; };
        const fundo = pega('--bg'), mudo = pega('--muted'), linha = pega('--rule'); s.remove();
        return { fundo, mudo, linha };
      });
      medidas.push({ t, modo, mudo: contraste(c.mudo, c.fundo), linha: contraste(c.linha, c.fundo) });
    }
  }
  await midia([]);
  const mais = medidas.filter((m) => m.modo === 'mais');
  r.ok('com "Aumentar contraste", texto secundário passa de 7:1 e linhas de 3:1, nos dois temas',
    mais.every((m) => m.mudo >= 7 && m.linha >= 3), medidas.map((m) => `${m.t}/${m.modo}: texto ${m.mudo.toFixed(1)}:1, linha ${m.linha.toFixed(1)}:1`));

  // transparência reduzida: o fundo do menu e a barra das páginas de leitura ficam opacos e sem desfoque
  await p.setViewport(COMPUTADOR);
  await midia([{ name: 'prefers-reduced-transparency', value: 'reduce' }]);
  await p.goto(url + '#uso', { waitUntil: 'domcontentloaded' }); await esperar(p, aberta, 'uso', 20000);
  await p.click('#sintonia'); await sleep(500);
  const veu = await p.$eval('.pausa-fundo', (f) => ({ fundo: getComputedStyle(f).backgroundColor, desfoque: getComputedStyle(f).backdropFilter }));
  await p.keyboard.press('Escape'); await sleep(300);
  await p.goto(url + 'uso/', { waitUntil: 'networkidle0' });
  const barra = await p.$eval('.le-topo', (f) => ({ fundo: getComputedStyle(f).backgroundColor, desfoque: getComputedStyle(f).backdropFilter }));
  await midia([]);
  const opaco = (c) => !/rgba|\/ 0?\.\d/.test(c.fundo) && c.desfoque === 'none';
  r.ok('com "Reduzir transparência", o menu e a barra das páginas de leitura ficam opacos', opaco(veu) && opaco(barra), { veu, barra });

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

  // poucos controles no alto: tema e idioma moram no menu; a tela de título mantém o idioma
  const alto = await p.evaluate(() => {
    const tem = (sel, c) => !!document.querySelector(sel + ' ' + c);
    return {
      pagina: [...document.querySelector('.topo-conta').children].map((x) => x.className.split(' ')[0]),
      titulo: { idioma: tem('.tt-topo', '.lang'), tema: tem('.tt-topo', '.tema-btn') },
      menu: { idioma: tem('.pausa-conta', '.lang'), tema: tem('.pausa-conta', '.tema-btn'), radio: tem('.pausa-conta', '.radio-btn') },
    };
  });
  r.ok('o alto das páginas tem só "Seu rádio" e o rádio virtual; tema e idioma estão no menu',
    alto.pagina.join(' ') === 'profile-chip radio-btn' && alto.titulo.idioma && !alto.titulo.tema && alto.menu.idioma && alto.menu.tema && alto.menu.radio, alto);

  r.ok('sem erros no console', !erros.length, erros.slice(0, 5));
  await b.close();
  return r.fim();
}

await sozinho(import.meta, rodar);
