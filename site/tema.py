"""Os dois temas do guia, Claro e Escuro. O guia segue o claro ou o escuro do aparelho e não tem escolha própria.

É o que pede o HIG da Apple (dark-mode.md › Best practices: "Avoid offering an app-specific appearance setting"): uma
escolha só do guia obriga a ajustar duas coisas para ter a aparência desejada, e o guia parece quebrado quando não
acompanha o aparelho.

  ui/css/tokens/tokens.css   os tokens do Claro, a base
  ui/css/tokens/escuro.css   um bloco :root { … } só com os tokens que mudam no Escuro

O resto sai daqui: o bloco do Escuro dentro de @media (prefers-color-scheme: dark), o papel quadriculado (--grid-img,
feito a partir de --grid), a cor da barra do navegador em cada modo (a de --bg) e os temas do catálogo.
As cores dos temas do firmware continuam no explorador de menus (temas.json), como conteúdo sobre o rádio.
"""
import pathlib
import re

TOKENS = pathlib.Path(__file__).parent / "ui" / "css" / "tokens"

# o primeiro é a base: os tokens dele são os de tokens.css
TEMAS = [
    {"id": "claro", "nome": {"pt": "Claro", "en": "Light"}, "esquema": "light"},
    {"id": "escuro", "nome": {"pt": "Escuro", "en": "Dark"}, "esquema": "dark"},
]
POR_ID = {t["id"]: t for t in TEMAS}
BASE = TEMAS[0]


def _tokens(arquivo):
    """Os tokens do bloco :root { … } de um arquivo, na ordem, sem os comentários."""
    texto = (TOKENS / arquivo).read_text(encoding="utf-8")
    m = re.search(r"^:root \{\n(.*?)\n\}", texto, re.S | re.M)
    if not m:
        raise SystemExit(f"tema: {arquivo} precisa de um bloco :root {{ … }}")
    return re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", re.sub(r"/\*.*?\*/", "", m[1], flags=re.S))


def mudancas(t):
    """O que o tema muda em relação à base."""
    return [] if t is BASE else _tokens(f"{t['id']}.css")


def valores(t):
    """Todos os tokens do tema, já com as mudanças."""
    v = dict(_tokens("tokens.css"))
    v.update(mudancas(t))
    return v


def grade(cor):
    """O papel quadriculado do fundo: uma linha de 1 px a cada 24 px, na cor --grid."""
    return ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24'%3E"
            f"%3Cpath d='M0 .5H24M.5 0V24' stroke='%23{cor.strip().lstrip('#')}' stroke-width='1' fill='none'/%3E%3C/svg%3E\")")


def _bloco(declaracoes, esquema, recuo="  "):
    linhas = [f"{recuo}{n}: {v.strip()};" for n, v in declaracoes]
    grid = dict(declaracoes).get("--grid")
    if grid:
        linhas.append(f"{recuo}--grid-img: {grade(grid)};")
    linhas.append(f"{recuo}color-scheme: {esquema};")
    return "\n".join(linhas)


def css():
    """Para a camada tokens, depois de tokens.css: o papel quadriculado do Claro e, com o aparelho no escuro, o Escuro."""
    escuro = POR_ID["escuro"]
    return (f":root {{ --grid-img: {grade(dict(_tokens('tokens.css'))['--grid'])}; }}\n"
            "/* aparelho no modo escuro: o tema Escuro (ui/css/tokens/escuro.css) */\n"
            f"@media (prefers-color-scheme: dark) {{\n  :root {{\n{_bloco(mudancas(escuro), escuro['esquema'], '    ')}\n  }}\n}}")


def escopo(t):
    """Os tokens do tema inteiros, para aplicar o tema a um pedaço da página (catálogo)."""
    return _bloco(list(valores(t).items()), t["esquema"])


def cabeca():
    """A cor da barra do navegador em cada modo do aparelho: a de --bg do tema que vale ali."""
    return "".join(f'<meta name="theme-color" content="{valores(t)["--bg"].strip()}" media="(prefers-color-scheme: {t["esquema"]})">\n'
                   for t in TEMAS)
