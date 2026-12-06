"""Datas das páginas do guia, tiradas do histórico do git.

revisao(arquivo, rota, idioma) devolve o dia (AAAA-MM-DD) da última mudança no texto da página: o .md do idioma e
os módulos que também são texto dela (EXTRA). Num clone raso (git clone --depth 1, o padrão do actions/checkout) o
histórico não existe; aí devolve None, e quem chama deixa a data de fora em vez de inventar uma. O CI busca o
histórico inteiro (fetch-depth: 0) para isso.

Mudanças ainda não registradas (sem commit) não contam: a data é a do que foi publicado.
"""
import functools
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
