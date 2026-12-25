// Navegação do guia interativo, nos dois idiomas: cada página abre pelo endereço, o menu abre e fecha, o ponteiro do
// botão segue o anel de leitura, a busca geral leva ao lugar certo, os endereços antigos ainda funcionam, a troca de
// idioma mantém a página e o fim de cada página leva à próxima.
import { navegador, isolar, relatorio, sleep, sozinho, esperar, CELULAR, COMPUTADOR } from './comum.mjs';

export async function rodar(url) {
  const r = relatorio('Navegação');
  const b = await navegador();
  const p = await b.newPage();
  const erros = [];
  await isolar(p, erros);
  const visivel = (rota) => p.evaluate((x) => { const a = document.getElementById('page-' + x); return !!a && !a.hidden; }, rota);

  for (const [lingua, tela] of [['', COMPUTADOR], ['en/', CELULAR]]) {
    const nome = lingua ? 'inglês' : 'português';
    await p.setViewport(tela);
    await p.goto(url + lingua, { waitUntil: 'networkidle0' });
    const rotas = await p.$$eval('article.page', (a) => a.map((x) => x.dataset.route));
    r.ok(`${nome}: 19 páginas no documento`, rotas.length === 19, rotas);
    let todas = true;
    const titulos = [];   // o título da aba de cada página: "Seção — DP-666: o guia definitivo"; no Início, o do guia
    const inicial = await p.title(), site = await p.$eval('meta[property="og:site_name"]', (m) => m.content);
    for (const rota of rotas) {
      await p.goto(url + lingua + '#' + rota, { waitUntil: 'domcontentloaded' });
      // sem placa de vídeo (como no GitHub Actions), o 3D da página hardware ocupa o navegador por vários segundos,
      // e a página seguinte só abre depois; por isso a espera é longa
      const ok = await esperar(p, (x) => { const a = document.getElementById('page-' + x); return a && !a.hidden && a.querySelector('h1, .tt'); }, rota, 20000);
      if (!ok) { todas = false; r.ok(`${nome}: a página ${rota} abre pelo endereço`, false); }
      const t = await p.evaluate((x) => ({ aba: document.title, h1: (document.querySelector('#page-' + x + ' h1') || {}).textContent || '' }), rota);
      const esperado = rota === 'inicio' ? inicial : t.h1.replace(/\s+/g, ' ').trim() + ' — ' + site;
      if (t.aba !== esperado) titulos.push(`${rota}: "${t.aba}"`);
    }
    r.ok(`${nome}: cada página abre pelo endereço`, todas);
    r.ok(`${nome}: o título da aba acompanha a página`, !titulos.length, titulos.slice(0, 4));

    // o menu: o botão de sintonia abre, Esc fecha
    await p.goto(url + lingua + '#uso', { waitUntil: 'networkidle0' }); await sleep(300);
    await p.click('#sintonia'); await sleep(450);
    r.ok(`${nome}: o botão de sintonia abre o menu`, await p.evaluate(() => !document.getElementById('menu').hidden && document.body.classList.contains('pausado')));
    await p.keyboard.press('Escape'); await sleep(450);
    r.ok(`${nome}: Esc fecha o menu`, await p.evaluate(() => document.getElementById('menu').hidden && !document.body.classList.contains('pausado')));

    // o ponteiro do botão aponta para a ponta do anel verde, que mostra quanto da página foi lido: os dois partem do
    // alto e giram no mesmo sentido, na mesma hora
    const ponteiro = [];
    for (const fracao of [0.1, 0.35, 0.6, 0.85]) {
      await p.evaluate((f) => { const a = document.querySelector('article.page:not([hidden])'); const ini = a.getBoundingClientRect().top + scrollY;
        window.scrollTo(0, ini + f * (a.offsetHeight - innerHeight)); }, fracao);
      await sleep(250);
      ponteiro.push(await p.evaluate(() => {
        const k = document.getElementById('sintonia'), pr = parseFloat(k.style.getPropertyValue('--p'));
        const m = new DOMMatrix(getComputedStyle(k.querySelector('.sk-ponteiro')).transform);
        const ang = (Math.atan2(m.b, m.a) * 180 / Math.PI + 360) % 360;   // 0 = para o alto, em sentido horário
        const anel = (pr * 360) % 360;
        return { progresso: +pr.toFixed(3), ponteiro: +ang.toFixed(1), anel: +anel.toFixed(1), diferenca: Math.min(Math.abs(ang - anel), 360 - Math.abs(ang - anel)) };
      }));
    }
    r.ok(`${nome}: o ponteiro do botão acompanha a ponta do anel de leitura`, ponteiro.every((x) => x.diferenca < 1) && ponteiro.some((x) => x.progresso > 0.2), ponteiro);
    await p.evaluate(() => window.scrollTo(0, 0)); await sleep(200);

    // a busca geral
    await p.click('#sintonia'); await sleep(450);
    await p.$eval('#q', (i) => { i.value = 'squelch'; i.dispatchEvent(new Event('input', { bubbles: true })); }); await sleep(400);
    const n = await p.$$eval('#results .result', (x) => x.length);
    r.ok(`${nome}: a busca acha squelch`, n > 3, n);
    const alvo = await p.$eval('#results .result', (a) => a.getAttribute('href') || a.dataset.r || '');
    await p.$eval('#results .result', (a) => a.click()); await sleep(900);
    r.ok(`${nome}: o resultado fecha o menu e abre uma página`, await p.evaluate(() => document.getElementById('menu').hidden && !!document.querySelector('article.page:not([hidden])')), alvo);
  }

  // perguntas de gente comum: a resposta aparece entre os três primeiros resultados
  for (const [lingua, casos] of [['', [['ssb', 'primeira escuta em SSB'], ['hora errada', 'Hora adiantada'], ['não liga', 'O rádio não liga'], ['lock', 'LOCK'], ['travado', 'LOCK'],
    ['sparkelec', 'Clones'], ['atualizar', 'gravação'], ['tela virada', 'Tela virada'], ['avião', 'aviação'], ['qual antena', 'Qual antena'], ['modificar', 'Preciso modificar'], ['radioamador', 'radioamador'], ['sem som', 'Sem som mesmo com sinal'],
    ['como comprar', 'Preços'], ['desenfase', 'Desênfase FM'], ['resetar', 'fábrica'], ['trocar firmware', 'Firmwares'], ['bateria', 'ateria']]],
  ['en/', [['ssb', 'first SSB session'], ['wrong time', 'Time 8 hours ahead'], ['won’t turn on', 'won’t turn on'], ['lock', 'LOCK'], ['update firmware', 'Firmware: Megatron'], ['plane', 'aviation'], ['which antenna', 'Which antenna'],
    ['fake', 'Clones'], ['no sound', 'No sound'], ['upside down', 'pside'], ['buy', 'Prices']]]]) {
    await p.goto('about:blank'); await p.goto(url + lingua + '#uso', { waitUntil: 'networkidle0' });
    await p.click('#sintonia'); await sleep(500);
    const erradas = [];
    for (const [pergunta, resposta] of casos) {
      await p.$eval('#q', (i, v) => { i.value = v; i.dispatchEvent(new Event('input', { bubbles: true })); }, pergunta); await sleep(200);
      const tres = await p.$$eval('#results .r-path', (a) => a.slice(0, 3).map((x) => x.textContent));
      if (!tres.some((x) => x.toLowerCase().includes(resposta.toLowerCase()))) erradas.push(`${pergunta}: ${tres.join(' | ') || 'nada'}`);
    }
    r.ok(`${lingua || 'pt'}: a busca responde a ${casos.length} perguntas comuns entre os três primeiros resultados`, !erradas.length, erradas);
    await p.keyboard.press('Escape'); await p.keyboard.press('Escape'); await sleep(300);
  }

  // endereços antigos
  await p.setViewport(COMPUTADOR);
  for (const [antiga, nova] of [['ajuda', 'problemas'], ['menus', 'ajustes'], ['placa', 'hardware'], ['/uso', 'uso'], ['Backup/', 'backup']]) {
    await p.goto(url + '#' + antiga, { waitUntil: 'networkidle0' }); await sleep(300);
    r.ok(`o endereço antigo #${antiga} abre ${nova}`, await visivel(nova));
  }

  // a troca de idioma mantém a página; nas páginas, o idioma mora no menu
  await p.goto(url + '#codigos', { waitUntil: 'networkidle0' }); await sleep(300);
  await p.click('#sintonia'); await sleep(450);
  await Promise.all([p.waitForNavigation({ waitUntil: 'networkidle0' }), p.click('.pausa-conta .lang-link')]);
  await sleep(400);
  r.ok('a troca de idioma mantém a página', p.url().includes('/en/') && await visivel('codigos') &&
    (await p.$eval('#page-codigos h1', (h) => h.textContent.trim())) === 'Screen messages and codes', p.url());

  // o fim da página leva à próxima
  await p.goto(url + '#uso', { waitUntil: 'networkidle0' }); await sleep(300);
  const prox = await p.$eval('#page-uso .prox-next', (a) => a.getAttribute('href'));
  await p.$eval('#page-uso .prox-next', (a) => a.click()); await sleep(500);
  r.ok('o link de próxima página abre a próxima', await visivel(prox.slice(1)), prox);

  // celulares estreitos, comuns e largos (360, 390 e 430 px), nos dois idiomas: nenhuma página rola de lado, nem o guia interativo
  // nem a página de leitura, e nada sai da tela; os controles da barra do alto não se encavalam
  for (const largura of [360, 390, 430]) {
    const ruins = [];
    for (const lingua of ['', 'en/']) {
      await p.setViewport({ width: largura, height: 800, isMobile: true, hasTouch: true, deviceScaleFactor: 2 });
      await p.goto(url + lingua, { waitUntil: 'networkidle0' });
      const rotas = await p.$$eval('article.page', (a) => a.map((x) => x.dataset.route));
      for (const rota of rotas) {
        await p.evaluate((x) => { location.hash = x; }, rota);
        await esperar(p, (x) => { const a = document.getElementById('page-' + x); return a && !a.hidden; }, rota, 20000); await sleep(250);
        const m = await p.evaluate(() => {
          const larg = document.documentElement.clientWidth, sai = [];
          for (const el of document.querySelectorAll('article.page:not([hidden]) *')) {
            const r = el.getBoundingClientRect();
            if (r.width && r.right > larg + 1 && !el.closest('.table-wrap, pre, .aj-chips, .aj-filtro, svg, canvas, .v3-tabs') && getComputedStyle(el).position !== 'fixed') sai.push(el.tagName.toLowerCase() + '.' + (el.className || '').toString().split(' ')[0]);
          }
          const barra = [...document.querySelectorAll('.topo-conta > *')].filter((x) => x.getBoundingClientRect().width).map((x) => x.getBoundingClientRect());
          const encavala = barra.some((a, i) => barra.some((b, j) => j > i && a.right > b.left + 1 && b.right > a.left + 1 && a.bottom > b.top + 1 && b.bottom > a.top + 1));
          return { rola: document.documentElement.scrollWidth > larg + 1, sai: sai.slice(0, 3), encavala };
        });
        if (m.rola || m.sai.length || m.encavala) ruins.push(`${lingua}${rota}: ${JSON.stringify(m)}`);
      }
      for (const rota of rotas.filter((x) => x !== 'inicio')) {
        await p.goto(url + lingua + rota + '/', { waitUntil: 'domcontentloaded' });
        if (await p.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth + 1)) ruins.push(`${lingua}${rota}/ rola de lado`);
      }
    }
    r.ok(`celular de ${largura} px, nos dois idiomas: nenhuma página rola de lado nem tem algo fora da tela, e a barra do alto não se encavala`, !ruins.length, ruins.slice(0, 6));
  }

  r.ok('sem erros no console', !erros.length, erros.slice(0, 5));
  await b.close();
  return r.fim();
}

await sozinho(import.meta, rodar);
