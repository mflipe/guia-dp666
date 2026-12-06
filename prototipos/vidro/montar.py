"""Monta o protótipo do vidro (Liquid Glass), publicado em /prototipo-vidro/, a partir do guia gerado em site/preview: uma cópia do guia com os estilos e
o script do protótipo, sem service worker, manifesto nem sitemap, e com noindex em todas as páginas."""
import pathlib, re, shutil, sys, urllib.parse

AQUI = pathlib.Path(__file__).parent
ORIGEM = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else AQUI.parent.parent / "site" / "preview"   # rode depois de site/build.py
DESTINO = AQUI / "saida" / "prototipo-vidro"
FORA = {"sw.js", "sitemap.xml", "manifest.webmanifest", "catalogo.html", ".publicado"}

if DESTINO.exists():
    shutil.rmtree(DESTINO)
shutil.copytree(ORIGEM, DESTINO, ignore=lambda d, nomes: [n for n in nomes if n in FORA or n.startswith("googled")])

css = (AQUI / "vidro.css").read_text(encoding="utf-8")
cabeca = (AQUI / "vidro-cabeca.js").read_text(encoding="utf-8")
corpo = (AQUI / "vidro.js").read_text(encoding="utf-8")

def mapa(direcao):
    """Um degradê num canal só: o vermelho varia na horizontal, o verde na vertical. No meio vale 128 (nada se mexe);
    nas bordas vai a 255 de um lado e a 0 do outro, e o fundo se curva ali, como na borda de uma lente."""
    cor = (lambda v: f"rgb({v},0,0)") if direcao == "h" else (lambda v: f"rgb(0,{v},0)")
    fim = 'x2="1" y2="0"' if direcao == "h" else 'x2="0" y2="1"'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" preserveAspectRatio="none">'
           f'<linearGradient id="g" x1="0" y1="0" {fim}>'
           f'<stop offset="0" stop-color="{cor(255)}"/><stop offset="0.16" stop-color="{cor(128)}"/>'
           f'<stop offset="0.84" stop-color="{cor(128)}"/><stop offset="1" stop-color="{cor(0)}"/></linearGradient>'
           f'<rect width="100" height="100" fill="url(#g)"/></svg>')
    return "data:image/svg+xml," + urllib.parse.quote(svg)

FILTRO = (
    '<svg class="vd-filtros" width="0" height="0" aria-hidden="true" focusable="false" style="position:absolute;width:0;height:0;overflow:hidden">'
    '<filter id="vd-lente" x="0" y="0" width="1" height="1" filterUnits="objectBoundingBox" primitiveUnits="objectBoundingBox" color-interpolation-filters="sRGB">'
    f'<feImage href="{mapa("h")}" x="0" y="0" width="1" height="1" preserveAspectRatio="none" result="h"/>'
    f'<feImage href="{mapa("v")}" x="0" y="0" width="1" height="1" preserveAspectRatio="none" result="v"/>'
    '<feComposite in="h" in2="v" operator="arithmetic" k1="0" k2="1" k3="1" k4="0" result="mapa"/>'
    '<feDisplacementMap in="SourceGraphic" in2="mapa" scale="0.1" xChannelSelector="R" yChannelSelector="G"/>'
    "</filter></svg>")

n = 0
for pagina in DESTINO.rglob("*.html"):
    h = pagina.read_text(encoding="utf-8")
    if 'name="robots"' not in h:
        h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
    h = re.sub(r'<link rel="manifest"[^>]*>\n?', "", h)
    h = h.replace('if ("serviceWorker" in navigator)', "if (false)")
    h = re.sub(r"<title>(.*?)</title>", lambda m: "<title>" + ("Glass prototype · " if 'lang="en"' in h[:300] else "Protótipo do vidro · ") + m.group(1) + "</title>", h, count=1)
    h = h.replace("</head>", f'<style id="vidro-css">\n{css}</style>\n<script>\n{cabeca}</script>\n</head>', 1)
    h = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + FILTRO, h, count=1)
    i = h.rindex("</body>")
    h = h[:i] + f"<script>\n{corpo}</script>\n" + h[i:]
    pagina.write_text(h, encoding="utf-8")
    n += 1
print(f"protótipo: {n} páginas em {DESTINO}")
