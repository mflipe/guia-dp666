"""A barra do alto do guia e o seletor de idioma, os mesmos em todas as páginas.

No guia interativo há uma barra só, fora das páginas, no alto de todas elas, também no Início: o idioma, o rádio
virtual, a busca e "Seu rádio", nessa ordem, em qualquer tamanho de tela. O seletor de idioma (PT | EN) é o mesmo na
barra, no rodapé do menu e nas páginas de leitura. Nelas, a barra leva o nome do guia, o seletor de idioma e o botão
que abre o guia interativo, porque a busca, o rádio virtual e o perfil só existem lá.
"""
from componentes import esc

LUPA = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg>'

ROTULO = {"pt": "Idioma", "en": "Language"}
# o título do link para o outro idioma, escrito no idioma de destino
CONVITE = {"pt": "Ler este guia em português", "en": "Read this guide in English"}
IDIOMAS = (("pt", "PT", "pt-BR"), ("en", "EN", "en"))


def idioma(lang, href, base=None):
    """O seletor PT | EN: o idioma da página marcado e o outro como link. base é o endereço do outro idioma sem a página;
    o guia interativo o completa com a página aberta (data-base), para a troca de idioma manter o lugar."""
    partes = []
    for codigo, nome, hreflang in IDIOMAS:
        if codigo == lang:
            partes.append(f'<span class="lang-on" aria-current="true" lang="{hreflang}">{nome}</span>')
        else:
            db = f' data-base="{esc(base)}"' if base is not None else ""
            partes.append(f'<a class="lang-link" href="{esc(href)}"{db} hreflang="{hreflang}" lang="{hreflang}" '
                          f'title="{CONVITE[codigo]}">{nome}</a>')
    return f'<div class="lang" role="group" aria-label="{ROTULO[lang]}">{"".join(partes)}</div>'


def busca(L):
    """O botão da busca: abre o menu com o campo de busca (o mesmo que a tecla /)."""
    return (f'<button class="topo-busca" type="button" data-buscar title="{esc(L["search_btn"])}" '
            f'aria-keyshortcuts="/">{LUPA}</button>')


def topo(L, seletor, radio, perfil):
    """A barra do alto do guia interativo, a mesma em todas as páginas: o idioma, o rádio virtual, a busca e o perfil.
    O header vira o marco (banner) da página para os leitores de tela."""
    return f'<header class="topo-conta">{seletor}{radio}{busca(L)}{perfil}</header>'
