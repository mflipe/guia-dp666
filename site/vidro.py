"""O vidro do guia (Liquid Glass, do iOS 26 e do macOS 26), nos controles que flutuam sobre o conteúdo.

O HIG da Apple (materials.md › Liquid Glass) reserva o vidro para os controles e a navegação que ficam por cima do
conteúdo, e pede para não usá-lo no conteúdo. No guia, ganham vidro o botão Menu, o cartão da seção, o rádio minimizado,
a barra das páginas de leitura e os botões sobre o 3D. O menu, as janelas e as barras das ferramentas ficam sólidos:
com tanto texto, o vidro precisaria de mais de 90% de tinta para ficar legível em todos os temas, e aí já não aparece.

Legibilidade: o vidro tem 80% da cor do tema (92% no botão de destaque), e o texto por cima passa de 4,5:1 mesmo com
preto ou branco puro atrás, em todos os temas. O Safari não informa ao site quando o aparelho pede "Reduzir
transparência", então o menu tem esse botão (a escolha fica neste navegador); no Chrome e no Edge, a preferência do
aparelho também vale. Com ela, o vidro fica sólido.

A lente (o fundo que se curva nas bordas do vidro) é um filtro SVG no backdrop-filter, que só os navegadores Chromium
aplicam. O filtro fica no começo do <body>, antes de qualquer vidro, e a classe .lente só entra nesses navegadores.
"""
import urllib.parse

from componentes import esc

CHAVE = "dp666.semVidro"   # a escolha "Reduzir transparência", guardada no navegador

# o ícone do botão: um quadro com riscos de vidro
ICONE = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="4" y="4" width="16" height="16" rx="4"/>'
         '<path d="M4 14 14 4M9 20 20 9"/></svg>')


def _mapa(direcao):
    """O mapa de deslocamento num canal só: o vermelho varia na horizontal, o verde na vertical. No meio vale 128 (o
    fundo não se mexe); nas bordas vai a 255 de um lado e a 0 do outro, e o fundo se curva ali, como na borda de uma
    lente."""
    cor = (lambda v: f"rgb({v},0,0)") if direcao == "h" else (lambda v: f"rgb(0,{v},0)")
    fim = 'x2="1" y2="0"' if direcao == "h" else 'x2="0" y2="1"'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" preserveAspectRatio="none">'
           f'<linearGradient id="g" x1="0" y1="0" {fim}>'
           f'<stop offset="0" stop-color="{cor(255)}"/><stop offset="0.16" stop-color="{cor(128)}"/>'
           f'<stop offset="0.84" stop-color="{cor(128)}"/><stop offset="1" stop-color="{cor(0)}"/></linearGradient>'
           f'<rect width="100" height="100" fill="url(#g)"/></svg>')
    return "data:image/svg+xml," + urllib.parse.quote(svg)


def filtro():
    """O filtro da lente, para o começo do <body>. As medidas são frações da caixa de cada vidro (objectBoundingBox)."""
    return ('<svg class="vidro-filtros" width="0" height="0" aria-hidden="true" focusable="false" '
            'style="position:absolute;width:0;height:0;overflow:hidden">'
            '<filter id="lente" x="0" y="0" width="1" height="1" filterUnits="objectBoundingBox" '
            'primitiveUnits="objectBoundingBox" color-interpolation-filters="sRGB">'
            f'<feImage href="{_mapa("h")}" x="0" y="0" width="1" height="1" preserveAspectRatio="none" result="h"/>'
            f'<feImage href="{_mapa("v")}" x="0" y="0" width="1" height="1" preserveAspectRatio="none" result="v"/>'
            '<feComposite in="h" in2="v" operator="arithmetic" k1="0" k2="1" k3="1" k4="0" result="mapa"/>'
            '<feDisplacementMap in="SourceGraphic" in2="mapa" scale="0.1" xChannelSelector="R" yChannelSelector="G"/>'
            "</filter></svg>\n")


def cabeca():
    """Antes de a página aparecer: a escolha "Reduzir transparência" guardada e a lente, só nos navegadores Chromium."""
    return ('<script>(function () { var r = document.documentElement;\n'
            f'  try {{ if (window.localStorage.getItem("{CHAVE}") === "true") r.classList.add("sem-vidro"); }} catch (e) {{ /* sem armazenamento */ }}\n'
            '  var m = navigator.userAgentData && navigator.userAgentData.brands;\n'
            '  if (m && m.some(function (x) { return /Chromium/.test(x.brand); })) r.classList.add("lente");\n'
            '})();</script>\n')


def botao(L):
    """O botão "Reduzir transparência", no rodapé do menu, ao lado do tema."""
    return (f'<button class="vidro-btn" type="button" aria-pressed="false">{ICONE}'
            f'<span class="vidro-btn-t">{esc(L["vidro_reduzir"])}</span></button>')
