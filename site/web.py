"""O que o site precisa além das páginas do guia.

- O manifesto e o service worker: o guia instalável no celular e no computador, e aberto sem internet depois da
  primeira visita (ui/sw.js explica a estratégia).
- As etiquetas de compartilhamento (Open Graph): título, descrição e imagem quando alguém manda o link.
- As páginas de leitura: cada página do guia ganha um endereço próprio (/codigos/, /en/codigos/), com o texto em
  HTML comum, sem depender de JavaScript. Os buscadores acham cada uma, o link compartilhado mostra o título da
  página, e quem chega por elas tem um botão para abrir o guia interativo.
- O mapa do site (sitemap.xml), com os endereços nos dois idiomas.

Os caminhos são relativos: raiz é a pasta da raiz do site vista da página ("" no início em português, "../" no
início em inglês e nas páginas de leitura em português, "../../" nas de leitura em inglês).
"""
import hashlib
import html
import json
import pathlib
import re

import barra
import i18n
import vidro

URL = "https://mflipe.github.io/guia-dp666/"
UI = pathlib.Path(__file__).parent / "ui"

# as fontes de letra que todas as páginas usam: entram na instalação do service worker; as outras (acentos raros,
# letras gregas) ficam guardadas quando aparecem
LETRAS_BASE = ["geist-sans-latin-400-normal.woff2", "geist-sans-latin-500-normal.woff2", "geist-sans-latin-600-normal.woff2",
               "geist-sans-latin-700-normal.woff2", "geist-mono-latin-400-normal.woff2", "geist-mono-latin-500-normal.woff2",
               "tektur-latin-500-normal.woff2", "tektur-latin-600-normal.woff2", "tektur-latin-700-normal.woff2"]


def esc(t):
    return html.escape(str(t), quote=True)


def endereco(lang, route=None):
    """Endereço completo do início do guia ou da página de leitura de uma rota."""
    return URL + ("en/" if lang == "en" else "") + (f"{route}/" if route else "")


def manifesto(L, lang):
    raiz = "../" if lang == "en" else ""
    m = {
        "name": L["app_nome"], "short_name": L["app_curto"], "description": L["app_desc"],
        "lang": L["html_lang"], "dir": "ltr",
        # cada idioma é um app: começa no próprio início; o escopo é o site inteiro, para a troca de idioma ficar no app
        "id": "./", "start_url": "./", "scope": raiz or "./",
        "display": "standalone", "background_color": "#eef1f5", "theme_color": "#eef1f5",
        "categories": ["education", "utilities"],
        "icons": [
            {"src": raiz + "icones/icone-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": raiz + "icones/icone-512.png", "sizes": "512x512", "type": "image/png"},
            {"src": raiz + "icones/icone-mascara-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
    }
    return json.dumps(m, ensure_ascii=False, indent=1) + "\n"


def cabeca(L, lang, raiz, url, titulo, descricao):
    """Ícones, manifesto, endereço canônico e as etiquetas de compartilhamento."""
    img = URL + f"img/compartilhar-{lang}.png"
    return "\n".join([
        f'<link rel="canonical" href="{url}">',
        f'<link rel="manifest" href="{raiz}{"en/" if lang == "en" else ""}manifest.webmanifest">',
        f'<link rel="icon" href="{raiz}icones/favicon.svg" type="image/svg+xml">',
        f'<link rel="icon" href="{raiz}icones/favicon-32.png" sizes="32x32" type="image/png">',
        f'<link rel="apple-touch-icon" href="{raiz}icones/apple-touch-icon.png">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{esc(L["app_nome"])}">',
        f'<meta property="og:title" content="{esc(titulo)}">',
        f'<meta property="og:description" content="{esc(descricao)}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{img}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{esc(L["og_alt"])}">',
        f'<meta property="og:locale" content="{L["og_locale"]}">',
        f'<meta property="og:locale:alternate" content="{L["og_locale_alt"]}">',
        '<meta name="twitter:card" content="summary_large_image">',
    ])


AUTOR = {"@type": "Person", "name": "mflipe", "url": "https://github.com/mflipe"}
LICENCA = "https://creativecommons.org/licenses/by/4.0/"


def json_ld(*objs):
    """Dados estruturados (schema.org) para buscadores, num só <script>."""
    dados = {"@context": "https://schema.org", "@graph": list(objs)} if len(objs) > 1 else {"@context": "https://schema.org", **objs[0]}
    texto = json.dumps(dados, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/ld+json">{texto}</script>'


def site_web(L, lang):
    return {"@type": "WebSite", "@id": endereco(lang) + "#site", "name": L["app_nome"], "url": endereco(lang),
            "inLanguage": L["html_lang"], "author": AUTOR, "license": LICENCA}


def artigo(L, lang, route, titulo, descricao, revisao=None):
    """Uma página do guia como artigo técnico: título, descrição, idioma, autor, licença e, quando o histórico do git
    estiver à mão, o dia da última mudança no texto."""
    url = endereco(lang, route)
    a = {"@type": "TechArticle", "headline": titulo, "name": titulo, "description": descricao, "url": url,
         "mainEntityOfPage": url, "inLanguage": L["html_lang"], "image": URL + f"img/compartilhar-{lang}.png",
         "author": AUTOR, "license": LICENCA, "creditText": L["credito"], "isAccessibleForFree": True,
         "isPartOf": {"@id": endereco(lang) + "#site"}, "about": {"@type": "Thing", "name": L["sobre"]}}
    if revisao:
        a["dateModified"] = revisao
    return a


def perguntas_frequentes(pares):
    """FAQPage a partir de pares (pergunta, resposta) que estão escritos na própria página."""
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}}
                                               for q, r in pares]}


def guia_completo(L, lang, secoes, rodape, tema_cabeca, pdf_nome):
    """Todas as páginas de leitura numa só, na ordem do menu, para imprimir ou salvar em PDF (testes/gerar-pdf.mjs faz o
    PDF a partir dela). secoes: (rota, título, grupo, html do texto). Fica fora dos buscadores: o texto já está nas
    páginas de leitura."""
    raiz = "../../" if lang == "en" else "../"
    indice = "".join(f'<li><a href="#{r}">{esc(t)}</a></li>' for r, t, _, _ in secoes)
    corpo = "".join(f'<section class="gc-secao" id="{r}" aria-labelledby="{r}-t"><p class="kicker">{esc(g)}</p>'
                    f'<h1 id="{r}-t">{esc(t)}</h1><div class="prose">{h}</div></section>' for r, t, g, h in secoes)
    return f"""<!DOCTYPE html>
<html lang="{L["html_lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
{tema_cabeca}<title>{esc(L["gc_titulo"])} — {esc(L["app_nome"])}</title>
<link rel="stylesheet" href="{raiz}estilo.css">
</head>
<body class="leitura guia-completo">
<div class="app"><div class="main">
<main id="main">
<article class="page" id="page-guia-completo">
<header class="page-head"><p class="kicker"><a class="kicker-raiz" href="../">DP-666</a></p><h1>{esc(L["app_nome"])}</h1>
<p class="lead">{esc(L["gc_intro"])}</p></header>
<p class="le-imprimir-p"><button type="button" class="btn-ghost le-imprimir">{esc(L["imprimir"])}</button>
<a class="btn-ghost gc-pdf" href="{pdf_nome}" download>{esc(L["gc_pdf"])}</a></p>
<nav class="gc-indice" aria-labelledby="gc-indice-t"><h2 id="gc-indice-t">{esc(L["le_paginas"])}</h2><ol>{indice}</ol></nav>
{corpo}
</article>
</main>
{rodape}
</div></div>
{IMPRIMIR_JS}
</body>
</html>
"""


def registro(raiz):
    """Registra o service worker depois que a página carrega, para não disputar a rede com ela."""
    return ('<script>if ("serviceWorker" in navigator) addEventListener("load", function () { '
            f'navigator.serviceWorker.register("{raiz}sw.js").catch(function () {{}}); }});</script>')


def service_worker(pasta):
    """Escreve sw.js na raiz do site gerado. A versão muda quando muda uma das páginas, e aí as cópias antigas saem."""
    modelo = (UI / "sw.js").read_text(encoding="utf-8")
    h = hashlib.sha1(modelo.encode())
    for p in ("index.html", "en/index.html", "estilo.css"):
        h.update((pasta / p).read_bytes())
    essencial = (["./", "en/", "manifest.webmanifest", "en/manifest.webmanifest", "estilo.css",
                  "icones/favicon.svg", "icones/icone-192.png"] + [f"letras/{a}" for a in LETRAS_BASE])
    texto = modelo.replace("{{VERSAO}}", h.hexdigest()[:12]).replace("{{ESSENCIAL}}", json.dumps(essencial))
    (pasta / "sw.js").write_text(texto, encoding="utf-8")


def sitemap(rotas, data_iso, datas=None):
    """Os inícios e as páginas de leitura nos dois idiomas, cada um com o par no outro idioma. datas: {(idioma, rota):
    AAAA-MM-DD}, o dia da última mudança de cada página; sem ela, vale data_iso."""
    linhas = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for rota in [None] + list(rotas):
        for lang in ("pt", "en"):
            dia = (datas or {}).get((lang, rota or "inicio")) or data_iso
            linhas.append(f"  <url><loc>{endereco(lang, rota)}</loc><lastmod>{dia}</lastmod>"
                          f'<xhtml:link rel="alternate" hreflang="pt-BR" href="{endereco("pt", rota)}"/>'
                          f'<xhtml:link rel="alternate" hreflang="en" href="{endereco("en", rota)}"/></url>')
    linhas.append("</urlset>")
    return "\n".join(linhas) + "\n"


def indice(L, corpo, com_h3=False):
    """O índice "Nesta página" das páginas de leitura: os títulos h2 (e h3, quando são eles que dividem a página). Fechado
    no celular; aberto e ao lado do texto na tela larga (ui/css/layout/leitura.css e ABRIR_INDICE_JS)."""
    itens = re.findall(r'<h([23]) id="([^"]+)"[^>]*>(.*?)</h\1>', corpo, re.S)
    itens = [(n, i, re.sub(r"<[^>]+>", "", t).strip()) for n, i, t in itens if n == "2" or com_h3]
    if len(itens) < 3:
        return ""
    lis = "".join(f'<li{" class=\"le-sub\"" if n == "3" else ""}><a href="#{i}">{t}</a></li>' for n, i, t in itens)
    return (f'<nav class="le-indice" aria-label="{esc(L["le_indice"])}"><details><summary>{esc(L["le_indice"])} '
            f'<span>{L["le_secoes"].format(n=len(itens))}</span></summary><ol>{lis}</ol></details></nav>')


# na tela larga, o índice já vem aberto; no celular, a pessoa abre
ABRIR_INDICE_JS = ('<script>(function () { var d = document.querySelector(".le-indice details"); '
                   'if (d && matchMedia("(min-width: 1180px)").matches) d.open = true; })();</script>')


def pagina_leitura(L, lang, route, titulo, grupo, descricao, meta, corpo, proximo, paginas, rodape, tema_cabeca, dados=""):
    """Uma página de leitura: o texto da página, sem o menu nem as ferramentas, com o link para o guia interativo."""
    raiz = "../../" if lang == "en" else "../"
    outra = "pt" if lang == "en" else "en"
    url = endereco(lang, route)
    lista = "".join(f'<li><a href="../{r}/"{" aria-current=\"page\"" if r == route else ""}>{esc(t)}</a></li>'
                    for r, t in paginas)
    return f"""<!DOCTYPE html>
<html lang="{L["html_lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{tema_cabeca}<title>{esc(titulo)} — {esc(L["app_nome"])}</title>
<meta name="description" content="{esc(descricao)}">
<meta name="author" content="mflipe">
<link rel="license" href="https://creativecommons.org/licenses/by/4.0/">
<link rel="alternate" hreflang="pt-BR" href="{endereco("pt", route)}">
<link rel="alternate" hreflang="en" href="{endereco("en", route)}">
{cabeca(L, lang, raiz, url, titulo, descricao)}
<link rel="preload" href="{raiz}letras/geist-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{raiz}estilo.css">
{dados}
</head>
<body class="leitura">
{vidro.filtro()}<header class="le-topo"><div class="le-topo-in">
  <a class="le-marca" href="../">{esc(L["app_nome"]).replace("DP-666", "DP-666<span class=\"le-marca-resto\">", 1)}</span></a>
  <nav class="le-acoes" aria-label="{esc(L["le_acoes"])}">
    {barra.idioma(lang, f"{raiz}{'en/' if outra == 'en' else ''}{route}/")}
    <a class="le-abrir" href="../#{route}">{esc(L["le_abrir"])}</a>
  </nav>
</div></header>
<div class="app"><div class="main">
<main id="main">
<article class="page" id="page-{route}">
<header class="page-head"><p class="kicker"><a class="kicker-raiz" href="../">DP-666</a><span aria-hidden="true"> › </span>{esc(grupo)}</p><h1>{esc(titulo)}</h1><p class="meta">{meta}</p></header>
<p class="le-aviso">{esc(L["le_aviso"])}</p>
<div class="le-util">{indice(L, corpo, com_h3=route == "ajustes")}{botao_imprimir(L)}</div>{ABRIR_INDICE_JS}
<div class="prose">{corpo}</div>
{proximo}
</article>
<nav class="le-paginas" aria-labelledby="le-paginas-t"><h2 id="le-paginas-t">{esc(L["le_paginas"])}</h2><ul>{lista}</ul></nav>
</main>
{rodape}
</div></div>
{registro(raiz)}
{IMPRIMIR_JS}
</body>
</html>
"""


# o botão de imprimir (ou salvar em PDF, pelo diálogo de impressão do navegador) das páginas de leitura e do guia
# completo; o endereço com ?imprimir, que o guia interativo usa, já abre o diálogo
IMPRIMIR_JS = ('<script>(function () { var b = document.querySelector(".le-imprimir"); '
               'if (b) b.addEventListener("click", function () { print(); }); '
               'if (/[?&]imprimir/.test(location.search)) addEventListener("load", function () { setTimeout(print, 300); }); })();</script>')


def pagina_404(rotas, tema_cabeca):
    """A página de erro do site (404.html, que o GitHub Pages serve para qualquer endereço que não existe), nos dois
    idiomas. Como ela aparece em qualquer pasta, todos os endereços são completos. O script sugere a página do guia mais
    parecida com o que foi digitado. rotas: {idioma: [(rota, título)]}."""
    base = i18n.SITE
    blocos = []
    for lang, L in (("pt", i18n.UI["pt"]), ("en", i18n.UI["en"])):
        lista = "".join(f'<li><a href="{endereco(lang, r)}">{esc(t)}</a></li>' for r, t in rotas[lang])
        blocos.append(f'''<section class="e4" lang="{L["html_lang"]}"><h1>{esc(L["e404_titulo"])}</h1>
<p>{esc(L["e404_texto"])}</p><p class="e4-talvez" data-lingua="{lang}" hidden>{esc(L["e404_talvez"])} <a></a></p>
<p><a class="btn-solid" href="{endereco(lang)}">{esc(L["e404_inicio"])}</a></p>
<nav aria-label="{esc(L["le_paginas"])}"><ul>{lista}</ul></nav></section>''')
    nomes = json.dumps({lang: {r: t for r, t in rotas[lang]} for lang in rotas}, ensure_ascii=False).replace("</", "<\\/")
    antigas = json.dumps({"placa": "hardware", "botoes": "uso", "ajuda": "problemas", "menus": "ajustes", "conectividade": "computador",
                          "firmware": "firmwares", "erros": "problemas", "menu": "ajustes"})
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{tema_cabeca}<title>{esc(i18n.UI["pt"]["e404_titulo"])} — {esc(i18n.UI["pt"]["app_nome"])}</title>
<meta name="robots" content="noindex">
<link rel="icon" href="{base}icones/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}estilo.css">
</head>
<body class="leitura erro-404">
<div class="app"><div class="main"><main id="main">
{blocos[0]}
{blocos[1]}
</main></div></div>
<script>(function () {{
  var nomes = {nomes}, antigas = {antigas};
  var partes = location.pathname.toLowerCase().replace(/\\.html?$/, "").split("/").filter(Boolean);
  var en = partes.indexOf("en") >= 0 || !/^pt/i.test(navigator.language || "pt"), ult = partes[partes.length - 1] || "";
  var rota = nomes.pt[ult] ? ult : antigas[ult] || Object.keys(nomes.pt).filter(function (r) {{ return ult.length > 3 && (r.indexOf(ult) >= 0 || ult.indexOf(r) >= 0); }})[0];
  if (en) {{ document.documentElement.lang = "en"; var m = document.getElementById("main"); m.insertBefore(m.lastElementChild, m.firstElementChild); }}
  if (rota) document.querySelectorAll(".e4-talvez").forEach(function (p) {{
    var l = p.dataset.lingua, a = p.querySelector("a");
    a.href = "{base}" + (l === "en" ? "en/" : "") + rota + "/"; a.textContent = nomes[l][rota]; p.hidden = false;
  }});
}})();</script>
</body>
</html>
"""


def botao_imprimir(L):
    return f'<p class="le-imprimir-p"><button type="button" class="btn-ghost le-imprimir">{esc(L["imprimir"])}</button></p>'
