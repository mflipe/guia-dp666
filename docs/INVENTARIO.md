# Inventário do guia DP-666

Estado em 06/12/2026, no commit `12eb593` do `main`, antes de qualquer mudança do brief "de 7,5 para 10/10" (Fase 0).
O que não deu para responder daqui está em [A verificar](#a-verificar), sem palpite.

## Em resumo

Um gerador em Python (`site/build.py`) lê o texto das seções em Markdown (`site/docs/`) e os dados das ferramentas
(módulos Python) e gera, em português e em inglês, dois tipos de página:

- **o guia interativo**: um único HTML por idioma (`/` e `/en/`), com as 15 seções, as ferramentas, o menu, a busca,
  os temas e o rádio virtual. A navegação é por `#rota`, sem recarregar a página;
- **as páginas de leitura**: uma por seção (`/<rota>/` e `/en/<rota>/`), leves, com título, descrição e cartão de
  compartilhamento próprios, para buscadores e links compartilhados. Cada uma leva ao mesmo lugar no guia interativo.

O GitHub Actions gera o site, roda os testes a cada envio e, no `main`, publica na branch `gh-pages`, que o GitHub
Pages serve em https://mflipe.github.io/guia-dp666/.

## O brief e o site de hoje

O brief partiu de uma leitura do site que não bate com o código em alguns pontos. O que vale hoje:

| O brief diz | No código |
|---|---|
| SPA de página única: uma URL para as 15 seções | Já há 30 endereços próprios (15 em PT e 15 em EN): as 14 páginas de leitura e o início, em cada idioma. O guia interativo continua navegando por `#rota`. |
| Título da aba fixo; sem description nem Open Graph por seção | As páginas de leitura têm `<title>`, `description`, `canonical`, `hreflang`, Open Graph e Twitter Card próprios. **Dentro do guia interativo**, o título da aba não muda ao trocar de seção. |
| Criar `sitemap.xml` e `robots.txt` | O `sitemap.xml` já lista as 30 URLs e foi enviado ao Search Console. Um `robots.txt` em `/guia-dp666/robots.txt` não seria lido: os robôs só leem `/robots.txt` na raiz do domínio (`mflipe.github.io`), que pertence a outro repositório. |
| Identidade com verde | O destaque é o âmbar de válvula (`--accent` `#8a5a00` no claro, `#f2b14c` no escuro), escolhido em nov/2026. |
| Etiquetas de origem "manual / firmware / código-base" e certeza "confirmado / provável / incerto" | Existem: "(manual)", "(firmware)", "(código-base)" e ✅ 🟡 ❓, explicadas no Início, e outras marcas por seção (ver [Origem e certeza](#origem-e-certeza)). |
| `.topo`, a barra superior fixa | A barra do alto é `header.topo-conta` (`site/barra.py`), a mesma em todas as páginas, e rola com a página. |

## Estrutura do repositório

| Caminho | O que é |
|---|---|
| `site/build.py` | O gerador. Para cada idioma: lê `site/docs`, monta as seções e as ferramentas, a busca, o menu, e grava o guia interativo; depois chama `web.py`. Gera também o catálogo de componentes. |
| `site/web.py` | Páginas de leitura, `manifest.webmanifest`, service worker (`sw.js`) e `sitemap.xml`. |
| `site/docs/*.md` | Texto das seções em português (`index.md` é o Início). |
| `site/docs/en/*.md` | O mesmo texto em inglês, arquivo por arquivo. |
| `site/i18n.py` | Textos da interface nos dois idiomas: navegação, nomes e descrições das páginas, rodapé, linha de data abaixo do título (`meta_ok`, `meta_rev`), tradução do modelo HTML e do JavaScript. |
| `site/i18n/*.json` | Tradução para o inglês dos dados das ferramentas, dos rótulos de firmware e dos diagramas. |
| `site/data.py`, `site/appdata.py` | Dados do hardware (componentes, barramentos, painel, checklist) e das ferramentas. |
| `site/menuspec.py`, `site/menuspec_en.py` | Os menus de ajustes dos dois firmwares, com a fonte de cada opção. |
| `site/didatica.py`, `site/didatica_en.py` | Explicação didática de cada opção de ajuste. |
| `site/diagrams.py` | Diagramas em SVG feitos para o guia, coloridos pelo tema. |
| `site/componentes.py`, `site/ui/componentes.js` | Componentes da interface (botão, nota, selo, opção…), em Python e em JS. |
| `site/layout.py` | Monta o modelo da página a partir de `site/ui/` e das camadas de CSS. |
| `site/tema.py`, `site/temas_radio.py`, `site/temas.json` | Temas: Automático, Claro, Escuro e os 17 do rádio. |
| `site/vidro.py`, `site/barra.py`, `site/radio_guia.py` | Vidro (Liquid Glass), a barra do alto e o botão do rádio virtual. |
| `site/app.js` | Ferramentas: simulador de botões, explorador de ajustes, assistente de problemas, busca de códigos, placa; o perfil "Seu rádio"; o tema; a carga do rádio virtual. |
| `site/ui/` | `cabeca.html`, `corpo.html`, `perfil.html`, `navegacao.js` (menu, busca geral, rotas), `sw.js`, `css/<camada>/`, `icones/`, `letras/`. |
| `site/radio/` | O rádio virtual (só carrega quando a pessoa abre). |
| `site/img/` | Fotos e texturas do rádio (WebP) e as imagens de compartilhamento. |
| `site/raiz/` | Arquivos copiados para a raiz do site (verificação do Search Console). |
| `viewer3d/` | Visualizadores 3D (three.js 0.187, empacotados com esbuild em `site/preview/js/viewer3d.js` e `viewer3d.en.js`). |
| `scripts/` | `publicar.sh` (publicar à mão), `copiar-para-pages.sh`, `verificar.py` (links e firmware), `versoes.json`, e geradores de dados: `fontes_freq.py`, `radio_virtual.py`, `temas.py`. |
| `testes/` | Suítes de teste em Puppeteer, regressão visual (`referencia/`), `medir.mjs`. |
| `.github/workflows/` | `testes-e-publicacao.yml` e `verificacao-semanal.yml`. |
| `LICENSE`, `LICENSE-CODE` | CC BY 4.0 para o conteúdo; MIT para o código. |

`site/preview/` é a saída do build e não é versionada.

## Como o site é gerado

```
cd viewer3d && npm ci && npm run build   # js/viewer3d.js e js/viewer3d.en.js
python3 site/build.py                    # tudo o mais, em site/preview/
```

1. Para cada idioma, `build.py` lê os 15 arquivos de `site/docs` (ou `site/docs/en`), converte o Markdown (pacote
   `markdown` 3.11) e insere no lugar dos marcadores as ferramentas, os diagramas (`<!--DIAGRAM:nome-->`) e os
   componentes. A ordem e os grupos das páginas vêm de `i18n.UI[lang]["nav"]`.
2. Quatro seções têm ferramenta junto (`JUNTAS` em `build.py`): Hardware (placa), Uso (simulador de botões),
   Problemas (assistente) e Ajustes (explorador). Em Problemas e Ajustes, a ferramenta é a página.
3. O CSS de `site/ui/css/` entra em camadas (`@layer` tokens, base, conteudo, componentes, ferramentas, layout,
   acesso); no guia interativo ele vai dentro do HTML, junto com o JavaScript. As páginas de leitura usam
   `estilo.css`.
4. `web.py` grava as páginas de leitura, o manifesto, o service worker e o sitemap.

**Strings PT/EN:** a interface em `site/i18n.py` (e `site/i18n/js_en.json` para o JS); o texto das seções em
`site/docs/en/`; os dados das ferramentas em `site/i18n/*.json`, `menuspec_en.py` e `didatica_en.py`. O inglês
espelha o português arquivo por arquivo.

**Datas (antes da Fase 2):** o rodapé mostrava "Prévia de {{UPDATED}}", com a data única de
`i18n.UI[lang]["updated"]` (21/11/2026), e não havia data por seção. Desde a Fase 2, cada página mostra "Verificado em"
com o dia da conferência (`site/verificacao.json`), o rodapé mostra a última verificação e leva à página Atualizações.
A última mudança de cada texto, pelo histórico do git, em 06/12/2026, antes da Fase 2:

| Seção | Último ajuste no texto (PT e EN) | Links externos |
|---|---|---|
| Início (`index`) | 18/11/2026 | 3 |
| Configuração para o Brasil (`brasil`) | 17/11/2026 | 18 |
| Hardware | 18/11/2026 | 18 |
| Uso do rádio (`uso`) | 21/11/2026 | 2 |
| Ajustes do rádio (`ajustes`)* | 17/11/2026 | 4 |
| Computador e conectividade | 17/11/2026 | 30 |
| Problemas comuns | 21/11/2026 | 11 |
| Mensagens e códigos da tela | 21/11/2026 | 7 |
| Megatron × oficial (`firmwares`) | 17/11/2026 | 7 |
| Uso da linha oficial (`oficial`) | 18/11/2026 | 11 |
| Recursos ocultos do Mod17 | 16/11/2026 | 4 |
| Backup e gravação | 16/11/2026 | 11 |
| Comparação com outros rádios | 17/11/2026 | 9 |
| Laboratório | 16/11/2026 | 19 |
| Fontes | 21/11/2026 | 126 |

\* O texto de Ajustes é curto porque o conteúdo está em `menuspec.py` e `didatica.py`.

## Endereços

- **Guia interativo:** `/` e `/en/`. Seções em `#rota` (`inicio`, `brasil`, `hardware`, `uso`, `ajustes`,
  `computador`, `problemas`, `codigos`, `firmwares`, `oficial`, `mod17`, `backup`, `comparacao`, `laboratorio`,
  `fontes`) e subseções em `#rota--ancora`.
- **Endereços antigos** (`ANTIGAS` em `site/ui/navegacao.js`): `#placa` → hardware, `#botoes` → uso, `#ajuda` →
  problemas, `#menus` e `#menu-oficial` → ajustes, `#conectividade` → computador. Os testes conferem.
- **Páginas de leitura:** `/<rota>/` e `/en/<rota>/`, com título no formato "Problemas comuns | DP-666: o guia
  definitivo", descrição de `i18n.py`, `canonical`, `hreflang` PT/EN, Open Graph e Twitter Card (imagem
  `img/compartilhar-pt.png` ou `-en.png`, 1200 × 630) e o link "Abrir no guia interativo".
- **JSON-LD:** só o guia interativo tem, um `TechArticle` escrito à mão em `site/ui/cabeca.html` (traduzido por
  `TEMPLATE_EN`). As páginas de leitura não têm.
- **Sitemap:** `sitemap.xml`, 30 URLs.

## Origem e certeza

O sistema está explicado no Início ("Como ler este guia", em `site/docs/index.md`):

- **Origem**, entre parênteses, quando importa: "(manual)" = manual oficial do Mod17; "(firmware)" = pacote, textos
  internos ou changelog do Mod17; "(código-base)" = comportamento do PE5PVB v2.00, de onde o Megatron deriva.
- **Certeza** nos recursos sem documentação: ✅, 🟡 (nome claro, funcionamento deduzido) e ❓ (só o nome, função
  incerta).
- No Markdown, basta escrever as marcas: `build.py` troca "(manual)", "(firmware)" e "(código-base)" por etiquetas
  (`PROVENANCE`, a partir de `L["prov"]`) e ✅ 🟡 ❓ por etiquetas com o nome do grau (`STATUS`, a partir de
  `L["status"]`: confirmado, provável, incerto). Conteúdo novo usa as mesmas marcas.

Além disso:

- **Ajustes:** cada opção leva os códigos das fontes (`FONTES` em `menuspec.py`): M = manual oficial, C = changelog
  da DEEPELEC, F = strings do firmware (não oficial), W = wiki da linha oficial, O = visto num aparelho.
- **Hardware:** cada componente tem selos de situação com tom (`tag-ok`, `tag-warn`, `tag-maybe`, `tag-muted`), como
  "Ativo", "NRND", "ILI9341 provável", "Sem ficha técnica".
- **No texto:** marcas como "(código-base)", "Causa provável", "Há relato, não confirmado", "previstos no código" e
  "reconhecidos pela DEEPELEC".
- **Fontes:** cada página termina com as fontes; a página Fontes reúne todas, por grupo (`SOURCE_GROUPS` em
  `build.py`). O rodapé conta 124 fontes citadas.

## Ferramentas e preferências

- **Busca geral** no menu; buscas próprias no explorador de ajustes, no assistente de problemas e na busca de códigos.
- **"Seu rádio"** (`localStorage` `dp666.perfil.v1`, com `fw` = `mod17` ou `oficial` e `rtc`): muda o simulador de
  botões e o explorador de ajustes. As tabelas do texto (códigos, problemas) não mudam.
- **Outras preferências guardadas:** `dp666.tema`, `dp666.semVidro`, `dp666.radio.painel`, `dp666.radio`,
  `dp666.radio.streams`, `dp666.botoes.vista`, `dp666.brasil.v1` (checklist), `dp666.leitura.v1.<idioma>`.
- **Sem internet:** o service worker guarda o guia na primeira visita (páginas: rede primeiro; arquivos: cópia
  guardada). Ignora as prévias `prototipo-*`.
- **3D:** os visualizadores só baixam quando a pessoa abre um deles.

## Publicação

- `.github/workflows/testes-e-publicacao.yml`: em cada envio e PR, gera o site e roda `node testes/todos.mjs`. No
  `main`, se passar, `scripts/copiar-para-pages.sh` copia `site/preview` para a `gh-pages` sem apagar o que não é do
  guia (as prévias `prototipo-*` e o arquivo do Search Console). O arquivo `.publicado` lista o que a última
  publicação pôs lá. Em cada PR, o trabalho `links` roda `scripts/verificar.py`.
- `.github/workflows/verificacao-semanal.yml`: toda segunda-feira, confere links e versões de firmware e abre (ou
  comenta) um aviso no repositório se achar algo.
- Antes e depois de cada publicação, o autor pede pontos de restauração: branches `checkpoint/antes-*` e
  `checkpoint/depois-*` (código) e `checkpoint/pages-antes-*` e `checkpoint/pages-depois-*` (site publicado).

## Testes

`node testes/todos.mjs` roda as seis suítes (o CI roda todas):

| Suíte | O que confere |
|---|---|
| `navegacao` | Cada página abre pelo endereço, menu, busca geral, endereços antigos, troca de idioma, próxima página, console sem erros. |
| `ferramentas` | Busca de códigos, explorador de ajustes, assistente de problemas, 3D só sob demanda. |
| `radio` | Rádio virtual dentro do guia e sozinho. |
| `web` | Manifesto e ícones, service worker, etiquetas de compartilhamento, páginas de leitura, sitemap. |
| `acessibilidade` | axe-core (WCAG 2.1 A e AA, alvo do WCAG 2.2, boas práticas) em todas as páginas, nos dois idiomas, nos temas claro e escuro e nos estados abertos. |
| `diretrizes` | Partes do HIG da Apple que valem para um site: áreas de toque, texto mínimo, Dynamic Type, área segura, contraste aumentado, vidro, barra do alto, sem rolagem lateral a 390 px. |

Fora do CI: `node testes/regressao-visual.mjs` (fotos do catálogo de componentes; as referências valem para a
máquina onde foram feitas), `node testes/gerar-imagens.mjs` (ícones e imagens de compartilhamento) e
`node testes/medir.mjs` (abaixo).

## Medições

`node testes/medir.mjs`, com o site servido com gzip, como o GitHub Pages faz. "4G lento" é o perfil do Lighthouse
(150 ms de ida e volta, 1,6 Mbit/s, processador 4× mais lento). Medido numa máquina de nuvem; servem para comparar
versões, não como número absoluto.

| Página | Cenário | Baixado (gzip) | Documento | CSS | JS | Letras | Imagens | 1ª pintura | Maior pintura | Carregada |
|---|---|---|---|---|---|---|---|---|---|---|
| Guia interativo (início) | rede rápida | 443 KB | 278 KB | 0 KB | 0 KB | 134 KB | 30 KB | 0,3 s | 0,3 s | 0,3 s |
| Guia interativo (início) | 4G lento | 443 KB | 278 KB | 0 KB | 0 KB | 134 KB | 30 KB | 0,6 s | 1,3 s | 2,6 s |
| Guia interativo em inglês | rede rápida | 437 KB | 272 KB | 0 KB | 0 KB | 134 KB | 30 KB | 0,2 s | 0,2 s | 0,2 s |
| Guia interativo em inglês | 4G lento | 437 KB | 272 KB | 0 KB | 0 KB | 134 KB | 30 KB | 0,7 s | 1,2 s | 2,6 s |
| Página de leitura (Problemas) | rede rápida | 213 KB | 9 KB | 25 KB | 0 KB | 179 KB | 0 KB | 0,1 s | 0,1 s | 0,1 s |
| Página de leitura (Problemas) | 4G lento | 213 KB | 9 KB | 25 KB | 0 KB | 179 KB | 0 KB | 0,8 s | 0,8 s | 1,6 s |

O guia interativo leva CSS e JS dentro do HTML (1,07 MB sem compressão, 278 KB com gzip).

| Peça que carrega sob demanda | Tamanho | Com gzip |
|---|---|---|
| Visualizadores 3D (painel, placa, ESP32, rádio por fotos), português (`js/viewer3d.js`) | 648 KB | 170 KB |
| Os mesmos, em inglês (`js/viewer3d.en.js`) | 648 KB | 169 KB |
| Texturas do rádio 3D (10 imagens `img/dp666-3d-*.webp`) | 241 KB | (WebP, sem gzip) |
| Rádio virtual (`radio/`, 5 arquivos) | 334 KB | 97 KB |

Os modelos 3D são montados em código (three.js); o único "modelo" baixado é o JavaScript acima, mais as texturas.

## Links externos

Conferidos em 06/12/2026 pelo trabalho `links` do CI (`scripts/verificar.py`, a partir dos servidores do GitHub):
**130 links**, **8 sem resposta** e **4 que recusam robôs**. As fontes citadas (124, pela contagem do rodapé) são
parte desses 130; os demais são links no meio do texto.

Sem resposta (404, endereço inexistente ou tempo esgotado):

| Link | Erro | Onde |
|---|---|---|
| `orelha2.radiolivre.org/…/Resposta_MC_Radio_Digital_March_2024.pdf` | 404 | brasil, fontes |
| `pl.fmdx.org/?p=13425` | 404 | comparacao, fontes |
| `rds.org.uk/2010/Glossary-Of-Terms.htm` | 404 | codigos, computador, fontes |
| `repositorio.mctic.gov.br/…/2010_port_290_03_30.pdf` | domínio não existe mais | brasil, fontes |
| `analog.com/en/products/max97220.html` | tempo esgotado | fontes |
| `analog.com/…/MAX97220A-MAX97220E.pdf` | tempo esgotado | fontes |
| `nxp.com/docs/en/data-sheet/PCA9555.pdf` | 404 | fontes |
| `nxp.com/products/radio/low-if-tuner-high-performance-one-chip:TEF668X` | 404 | fontes |

Recusam robôs (403 ou 429; podem estar bons para pessoas): `device.report/m/c8b05dfa…`, `github.com/PE5PVB/…/partitions.csv`,
`digikey.co.nz/…/u_fl-and-w_fl-series-connectors/…`, `fruugo.ie/upgrade-ats125-esp32-…`.

Firmware na mesma verificação: linha oficial publicada v2.20 e em desenvolvimento v2.20.12 (o guia documenta
v2.20.12); Megatron 2.0.15mod17 (o guia documenta 2.0.15mod17).

## Estado de cada fase do brief

| Fase | Item | Hoje |
|---|---|---|
| 1 | Página por seção, title, description, canonical, OG, Twitter | Feito nas páginas de leitura; o título da aba acompanha a seção também no guia interativo (Fase 1). |
| 1 | Formato "Nome da seção — DP-666: o guia definitivo" | Feito (Fase 1). |
| 1 | Description de 120 a 155 caracteres | Feito (Fase 1): `L["seo"]` em `i18n.py`; a frase curta do menu continua em `L["desc"]`. |
| 1 | Hashes antigos | Funcionam dentro do guia interativo; não redirecionam para as páginas de leitura, que não têm as ferramentas. Decisão do Marcos em 07/12/2026: manter assim. |
| 1 | Sitemap e robots.txt | Sitemap feito (32 URLs desde a Fase 2, com Atualizações); robots.txt não se aplica (ver acima). |
| 1 | JSON-LD (TechArticle, FAQPage) | Feito (Fase 1): `WebSite` e `TechArticle` em todas as páginas, `FAQPage` no Início, gerados por `web.py`. |
| 2 | Rodapé sem "Prévia", data por seção, página Atualizações | Feito (Fase 2): as 15 páginas conferidas em 06/12/2026, afirmação por afirmação (registro em `docs/VERIFICACAO-2026-12.md`); "Verificado em" abaixo de cada título; página Atualizações (PT e EN). |
| 2 | Bateria "cerca de 15 h" como dado do fabricante | Feito (Fase 2): "segundo a DEEPELEC", com o post de lançamento como fonte. |
| 2 | Data da consulta à Anatel | Feito (Fase 2): "consulta feita até 16/11/2026 e não refeita depois; a verificar". |
| 2 | Verificador de links | Feito (Fase 2): dos 8 links sem resposta, 4 trocados, 2 marcados como fora do ar e 2 (Analog Devices) mantidos porque existem; o verificador separa os já marcados. |
| 3 | Fotos reais | Há fotos do rádio de fora, com crédito (Uso do rádio). Fase 7 (07/12/2026): duas fotos da tela no Megatron Mod17, a principal e a vista avançada de RDS, com o nome e o texto da emissora borrados, em Uso do rádio e em Megatron × oficial. Faltam fotos de dentro do rádio (Hardware), dos menus e das portas: dependem de fotos novas do Marcos. |
| 3 | Primeiros passos, glossário | Feito (Fase 3): Primeiros passos em PT e EN, no grupo Começar e num atalho logo abaixo do título do Início; glossário com 32 termos, ligado à primeira vez de cada termo nas outras páginas. |
| 3 | Imagem quando não há WebGL | Feito (Fase 3): sem WebGL, a placa e o ESP32 viram imagens fixas (`site/img/sem3d-*`), o rádio vira a foto montada e os controles abrem na visualização simples; nada do 3D é baixado. |
| 4 | Testes a 360 e 430 px | Feito (Fase 4): em cada página, nos dois idiomas, nada rola de lado nem sai da tela, e a barra do alto não se encavala (`navegacao.mjs`). |
| 4 | Filtro do "Seu rádio" nas tabelas | Feito (Fase 4): Códigos da tela, Problemas comuns e Ajustes mostram só o que vale para o firmware escolhido (marcado no Markdown com `<!--SO:…-->`), com o selo "Você está vendo…" e o botão "Ver tudo"; a escolha fica guardada. |
| 4 | "Encontrou um erro?", selo "Testado na versão" | Feito (Fase 4): no fim de cada página, uma issue nova no GitHub com a página preenchida; selo "Testado num DP-666 com o Megatron Mod17 de 05/04/2025" nas seções Modo de gravação, Fazer o backup completo e Restaurar o backup. |
| 4 | Imprimir e PDF | Feito (Fase 4): botão nas páginas de leitura, "Versão para imprimir" no guia interativo, o guia completo (`guia-completo/`) e o PDF único, gerado no CI. |
| 4b | Teclas do simulador ≥ 44 px | Feito (Fase 4b): `.sim-rot` e `.sim-key` com 44 × 44 em qualquer largura; `.sim-key.small` com 0,8 rem. |
| 4b | Safe-area superior | Feito (Fase 4b): o corpo do guia interativo desvia da ilha da câmera; nas páginas de leitura, a barra já desviava, e o deslocamento dobrado no celular foi corrigido. |
| 4b | Texto no maior tamanho (Dynamic Type) | Feito (Fase 4b): 200% e 310% em todas as páginas, sem cortes nem rolagem lateral (opções e detalhes dos ajustes quebram a linha). |
| 4b | Realce de toque | Decidido (Fase 4b): sem o retângulo cinza do iOS; links e botões ficam mais claros enquanto o dedo está neles. |
| 5 | Preços datados, tabela lado a lado, vídeos | Feito (Fase 5): Comparação com a tabela lado a lado (o que a fonte não diz fica "—") e os preços vistos em anúncios na busca de 06/12/2026, com o aviso de que mudam; o preço do Headless TEF Lite ficou "a verificar". Vídeos de terceiros em Uso do rádio, com a descrição tirada do título. |
| 5 | CI com links e teste de fumaça em cada PR | Feito (Fase 5): o job de links reprova o PR com link quebrado de verdade e sem aviso (`verificar.py --falhar`); o teste de fumaça (`fumaca.mjs`) roda antes da bateria inteira. |

## A verificar

- Teste num iPhone real: não há aparelho neste ambiente; os testes usam emulação do Chrome.
- O que aparece hoje no lugar dos visualizadores 3D num navegador sem WebGL.
- A data real da consulta à Anatel citada em `brasil.md`.
