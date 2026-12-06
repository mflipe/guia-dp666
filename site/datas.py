"""Datas das páginas do guia: a da última mudança no texto (histórico do git) e a da última conferência contra as fontes
(site/verificacao.json).

revisao(arquivo, rota, idioma) devolve o dia (AAAA-MM-DD) da última mudança no texto da página: o .md do idioma e
os módulos que também são texto dela (EXTRA). Num clone raso (git clone --depth 1, o padrão do actions/checkout) o
histórico não existe; aí devolve None, e quem chama deixa a data de fora em vez de inventar uma. O CI busca o
histórico inteiro (fetch-depth: 0) para isso.

Mudanças ainda não registradas (sem commit) não contam: a data é a do que foi publicado.

verificada(rota) devolve o dia em que a página foi conferida, afirmação por afirmação, contra as fontes. Essa data só
muda à mão, depois de uma conferência de verdade; um commit sozinho não a muda.
"""
import functools
import json
import pathlib
import subprocess

RAIZ = pathlib.Path(__file__).resolve().parent.parent

# além do .md, os arquivos que também são texto de uma página (as ferramentas leem daqui)
EXTRA = {
    "ajustes": ["site/menuspec.py", "site/didatica.py"],
    "hardware": ["site/data.py", "site/appdata.py"],
    "uso": ["site/appdata.py"],
}
EXTRA_EN = {
    "ajustes": ["site/menuspec_en.py", "site/didatica_en.py", "site/i18n/menuspec_en.json"],
    "hardware": ["site/i18n/data_en.json", "site/i18n/appdata_en.json"],
    "uso": ["site/i18n/appdata_en.json"],
}


@functools.lru_cache(maxsize=None)
def _git(*args):
    try:
        r = subprocess.run(["git", *args], cwd=RAIZ, capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout.strip() if r.returncode == 0 else None


def historico():
    """O histórico do git está inteiro aqui (não é um clone raso nem uma pasta sem git)."""
    return _git("rev-parse", "--is-shallow-repository") == "false"


def revisao(arquivo, rota, idioma):
    if not historico():
        return None
    md = f"site/docs/{'en/' if idioma == 'en' else ''}{arquivo}.md"
    arquivos = [md] + EXTRA.get(rota, []) + (EXTRA_EN.get(rota, []) if idioma == "en" else [])
    return _git("log", "-1", "--format=%cs", "--", *arquivos) or None


@functools.lru_cache(maxsize=None)
def _verificacao():
    return json.loads((RAIZ / "site" / "verificacao.json").read_text(encoding="utf-8"))


def verificada(rota):
    """O dia (AAAA-MM-DD) em que a página foi conferida contra as fontes (site/verificacao.json), ou None."""
    return _verificacao()["paginas"].get(rota)


def historica(rota):
    """Páginas que são registro (Atualizações): mostram a data da última mudança, sem "a verificar"."""
    return rota in _verificacao().get("historico", [])


def ultima_verificacao():
    """A conferência mais recente entre todas as páginas."""
    return max(_verificacao()["paginas"].values())


MESES_EN = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
            "November", "December")


def escrever(iso, idioma):
    """'2026-12-06' em 06/12/2026 (pt) ou December 6, 2026 (en), como no texto das páginas."""
    a, m, d = iso.split("-")
    return f"{MESES_EN[int(m) - 1]} {int(d)}, {a}" if idioma == "en" else f"{d}/{m}/{a}"
