"""As ilustrações da página Antenas, em SVG próprio, com as cores do tema da página.

Em todas, o que está na cor de destaque é a antena; o resto (casa, móveis, cabo, rádio) é tinta diluída. As cenas usam
as peças de isometrico.py e os materiais de ui/css/conteudo/ilustracoes.css. Cada desenho tem uma versão só, de 360
unidades de largura, que serve no celular e no computador: os textos, de 12 unidades ou mais, ficam acima dos mínimos
conferidos em testes/diretrizes.mjs. O rádio é um portátil genérico, de propósito: não reproduz o desenho do DP-666.

No texto da página, <!--ANTENA:nome--> vira a figura."""
import math
import pathlib
import re
from html import escape

from diagrams import figure
from isometrico import C30, Cena, n, tubo

W = 360
ESTILO = (pathlib.Path(__file__).parent / "ui/css/conteudo/ilustracoes.css").read_text(encoding="utf-8")


def _t(lang, pt, en):
    return en if lang == "en" else pt


def _txt(x, y, s, cls="i-s", a="middle"):
    return f'<text class="{cls}" x="{n(x)}" y="{n(y)}" text-anchor="{a}">{escape(s)}</text>'


def _guia(*pontos):
    """Linha de chamada, do texto até a peça, com um ponto na ponta."""
    d = " ".join(f"{n(x)},{n(y)}" for x, y in pontos)
    x, y = pontos[-1]
    return f'<polyline class="i-guia" points="{d}"/><circle class="i-ponta" cx="{n(x)}" cy="{n(y)}" r="2.2"/>'


def _seta(x1, y1, x2, y2, cls="i-guia", duas=False, t=6):
    """Linha com ponta de seta (ou duas, para medidas)."""
    ang = math.atan2(y2 - y1, x2 - x1)

    def ponta(x, y, a):
        q = [(x, y)] + [(x - t * math.cos(a + k), y - t * math.sin(a + k)) for k in (.42, -.42)]
        return '<polygon class="i-ponta" points="' + " ".join(f"{n(u)},{n(v)}" for u, v in q) + '"/>'
    return (f'<line class="{cls}" x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}"/>' + ponta(x2, y2, ang)
            + (ponta(x1, y1, ang + math.pi) if duas else ""))


def _raio(x, y, k=1, cls="i-ruido"):
    """O zigue-zague do ruído elétrico."""
    q = [(0, 0), (6, -8), (9, 2), (16, -9), (19, 3), (26, -7), (29, 0)]
    return f'<polyline class="{cls}" points="' + " ".join(f"{n(x + a * k)},{n(y + b * k)}" for a, b in q) + '"/>'


def _ondas(x, y, ang, k=1, quantas=3, cls="i-onda"):
    """Arcos de onda, abrindo na direção do ângulo (graus)."""
    s = ""
    for i in range(quantas):
        r = (7 + 6.5 * i) * k
        a0, a1 = math.radians(ang - 38), math.radians(ang + 38)
        s += f'<path class="{cls}" d="M{n(x + r * math.cos(a0))},{n(y + r * math.sin(a0))} A{n(r)},{n(r)} 0 0 1 {n(x + r * math.cos(a1))},{n(y + r * math.sin(a1))}"/>'
    return s


def _radio(c, x, y, z, k=1.0, haste=0):
    """Um rádio portátil genérico, de frente para a esquerda: alto-falante, mostrador e botão."""
    L, P, A = 15 * k, 4.4 * k, 9 * k
    if haste:
        c.tubo([(x + L * .9, y + P * .4, z + A), (x + L * .9, y + P * .4, z + A + haste)], 2.4, "a")
    c.caixa(x, y, z, L, P, A, "e")
    Y = y + P
    c.disco(x + 4.4 * k, Y, z + 4.5 * k, 3 * k, "y", "i-e3")
    for r in (2.2, 1.3, .5):
        c.disco(x + 4.4 * k, Y, z + 4.5 * k, r * k, "y", "i-fio")
    c.face([(x + 8.6 * k, Y, z + 4.8 * k), (x + 14 * k, Y, z + 4.8 * k), (x + 14 * k, Y, z + 7.8 * k), (x + 8.6 * k, Y, z + 7.8 * k)], "i-tela")
    c.disco(x + 12.6 * k, Y, z + 2.4 * k, 1.3 * k, "y", "i-m2 i-b")
    c.disco(x + 9.6 * k, Y, z + 2.4 * k, .7 * k, "y", "i-m2")


def _mesa(c, x, y, dx, dy, z, m="w"):
    c.face([(x + .6, y + .6, 0), (x + dx + 1.6, y + .6, 0), (x + dx + 1.6, y + dy + 1, 0), (x + .6, y + dy + 1, 0)], "i-sombra")
    for px, py in ((x + .4, y + .4), (x + dx - 1.4, y + .4), (x + .4, y + dy - 1.4), (x + dx - 1.4, y + dy - 1.4)):
        c.caixa(px, py, 0, 1, 1, z - .9, m)
    c.caixa(x, y, z - .9, dx, dy, .9, m)


def _curva(a, b, c, d, k=9):
    """Uma curva de Bézier em 3D, para cabos."""
    return [tuple((1 - t) ** 3 * a[i] + 3 * (1 - t) ** 2 * t * b[i] + 3 * (1 - t) * t * t * c[i] + t ** 3 * d[i] for i in range(3)) for t in (j / k for j in range(k + 1))]


def _pendurado(pontos, barriga):
    """Um fio preso em cada ponto, com a barriga que o peso faz entre eles."""
    q = [pontos[0]]
    for a, b in zip(pontos, pontos[1:]):
        for i in range(1, 7):
            t = i / 6
            q.append(tuple(a[k] + (b[k] - a[k]) * t - (4 * t * (1 - t) * barriga if k == 2 else 0) for k in range(3)))
    return q


def _parede(c, x, y, dx, dy, h):
    c.caixa(x, y, 0, dx, dy, h, "p")


# ---------------------------------------------------------------- fio no alto do cômodo
def fio(L):
    c = Cena(168, 160, 4.7)
    c.caixa(-1.2, -1.2, -1.4, 42.4, 36.4, 1.4, "f")
    _parede(c, -1.2, -1.2, 1.2, 36.4, 25)
    _parede(c, 0, -1.2, 41.2, 1.2, 25)
    # janela, na parede da esquerda, e a luz dela no chão
    c.face([(4, 10, .02), (18, 12, .02), (18, 25, .02), (4, 23, .02)], "i-luz")
    c.face([(0, 9, 8.5), (0, 24, 8.5), (0, 24, 20), (0, 9, 20)], "i-m1 i-b")
    for a, b in ((9.8, 16.1), (16.9, 23.2)):
        c.face([(0, a, 9.3), (0, b, 9.3), (0, b, 19.2), (0, a, 19.2)], "i-g1 i-b")
        c.face([(0, a + 1, 9.3), (0, a + 3, 9.3), (0, b - .4, 19.2), (0, b - 2.4, 19.2)], "i-luz")
    c.caixa(0, 8.6, 7.7, 1, 15.8, .8, "p")
    # estante com livros
    c.sombra(7, 3.4, 6, 3)
    c.caixa(2, 0, 0, 11, 3.6, 17, "w")
    for z in (1, 6.2, 11.4):
        c.face([(2.7, 3.6, z), (12.3, 3.6, z), (12.3, 3.6, z + 4.6), (2.7, 3.6, z + 4.6)], "i-e3")
        x = 3
        for i, (w, h) in enumerate(((1, 3.9), (.8, 3.3), (1.2, 4.1), (.7, 3.6), (1, 3), (.9, 3.8), (1.1, 3.4))):
            if (i + int(z)) % 5 != 4:
                c.face([(x, 3.6, z), (x + w, 3.6, z), (x + w, 3.6, z + h), (x, 3.6, z + h)], ("i-m1", "i-p1", "i-m2", "i-w1")[(i + int(z)) % 4] + " i-b")
            x += w + .32
    # tapete, mesa, rádio
    c.face([(12, 14, .03), (32, 14, .03), (32, 28, .03), (12, 28, .03)], "i-p2 i-b")
    c.face([(13.4, 15.4, .04), (30.6, 15.4, .04), (30.6, 26.6, .04), (13.4, 26.6, .04)], "i-fio")
    _mesa(c, 18, 1, 19, 9, 7.6)
    _radio(c, 22, 3.4, 7.6, .66, 0)
    a = (22 + 15 * .66 * .9, 3.4 + 4.4 * .66 * .4)
    c.tubo([(*a, 7.6 + 5.9), (*a, 18.6)], 2, "m")
    # o fio: da ponta solta, pela janela e pelo canto, até a telescópica
    ganchos = [(.5, 33, 22.8), (.5, 22, 22.8), (.5, 11, 22.8), (.5, .5, 22.8), (10, .5, 22.8), (20, .5, 22.8)]
    fio = _pendurado(ganchos, .5) + _pendurado([(20, .5, 22.8), (a[0], a[1], 17.6)], 1.6)[1:]
    c.tubo(fio, 2, "a")
    for q in ganchos:
        c.disco(*q, .42, "x" if q[1] > 1 else "y", "i-m1 i-b")
    clip = c.p(a[0], a[1], 17.6)
    # luminária de LED e carregador, longe
    c.sombra(7, 29.5, 3)
    c.cilindro(7, 29.5, 0, 1.5, .5, "e")
    c.tubo([(7, 29.5, .5), (7, 29.5, 11.5)], 2, "m")
    u, v = c.p(7, 29.5, 11)
    c.add(f'<path class="i-m1 i-b" d="M{n(u - 7)},{n(v - 15)} L{n(u + 7)},{n(v - 15)} L{n(u + 14)},{n(v + 3)} A14,5.4 0 0 1 {n(u - 14)},{n(v + 3)} Z"/>',
          _raio(u - 34, v - 2, .62), _raio(u + 18, v - 2, .62))
    b = [c.svg()]
    # detalhe: a garra jacaré na telescópica
    lx, ly, r = 306, 292, 46
    b += [f'<path class="i-guia" d="M{n(clip[0] + 3)},{n(clip[1] + 4)} L{lx - 6},{ly - r}"/><circle class="i-ponta" cx="{n(clip[0])}" cy="{n(clip[1])}" r="2.4"/>',
          f'<circle class="i-lente" cx="{lx}" cy="{ly}" r="{r}"/><clipPath id="ant-lente-fio"><circle cx="{lx}" cy="{ly}" r="{r - 1}"/></clipPath><g clip-path="url(#ant-lente-fio)">',
          tubo(f"M{lx + 14},{ly + 60} V{ly + 8}", 13, "m"), tubo(f"M{lx + 14},{ly + 6} V{ly - 60}", 9, "m"), f'<path class="i-tm0" style="stroke-width:3" d="M{lx + 7},{ly + 7} h14"/>',
          tubo(f"M{lx - 60},{ly + 20} C{lx - 44},{ly + 18} {lx - 40},{ly + 8} {lx - 30},{ly + 4}", 6.5, "a"),
          f'<path class="i-tm1" style="stroke-width:3" d="M{lx - 31},{ly + 4} L{lx - 22},{ly}"/>',
          f'<path class="i-m2 i-b" d="M{lx - 28},{ly - 5} L{lx - 8},{ly - 14} L{lx + 24},{ly - 9} L{lx + 24},{ly - 4} L{lx + 20},{ly - 6} L{lx + 16},{ly - 3} L{lx + 12},{ly - 6} L{lx + 8},{ly - 3} L{lx - 6},{ly - 2} L{lx - 25},{ly + 4} Z"/>',
          f'<path class="i-m1 i-b" d="M{lx - 27},{ly + 2} L{lx - 6},{ly} L{lx + 8},{ly} L{lx + 12},{ly + 3} L{lx + 16},{ly} L{lx + 20},{ly + 3} L{lx + 24},{ly + 1} L{lx + 24},{ly + 6} L{lx - 6},{ly + 11} L{lx - 25},{ly + 9} Z"/>',
          f'<circle class="i-e2" cx="{lx - 9}" cy="{ly - 1}" r="2.6"/></g>',
          _txt(lx, ly + r + 16, _t(L, "garra jacaré", "alligator clip"), "i-r")]
    k = c.p(.5, 27.5, 22.4)
    b += [_txt(12, 16, _t(L, "fio encapado, 5 a 14 m", "insulated wire, 5 to 14 m"), "i-r", "start"), _txt(12, 32, _t(L, "no alto, junto à janela", "up high, by the window"), "i-s", "start"),
          _guia((40, 40), (k[0], k[1] - 3)),
          _txt(12, 318, _t(L, "lâmpada LED e carregador:", "LED lamp and charger:"), "i-r", "start"), _txt(12, 334, _t(L, "o mais longe possível", "as far away as possible"), "i-s", "start")]
    return _t(L, "Um cômodo com janela, estante e mesa. O fio corre no alto das paredes, passa por cima da janela e desce até a telescópica do rádio, na mesa. Um detalhe ampliado mostra a garra jacaré prendendo a ponta descascada do fio na telescópica. A luminária de LED fica no canto oposto.",
              "A room with a window, a bookcase and a table. The wire runs along the top of the walls, passes over the window and comes down to the radio’s telescopic antenna, on the table. An enlarged detail shows the alligator clip holding the stripped end of the wire on the telescopic antenna. The LED lamp is in the opposite corner."), \
        _t(L, "Fio no alto do cômodo", "Wire up high in the room"), 360, "".join(b), \
        _t(L, "Fio comum dentro de casa, para ondas curtas: no alto das paredes, de preferência passando por uma janela, e preso na telescópica.",
           "Plain wire indoors, for shortwave: along the top of the walls, ideally past a window, and clipped to the telescopic antenna.")


# ---------------------------------------------------------------- dipolo de FM
def _lobo(c, z, raio, f, passo=6):
    """A figura de recepção, deitada na altura z: raio × f(ângulo)."""
    q = [(raio * f(math.radians(t)) * math.cos(math.radians(t)), raio * f(math.radians(t)) * math.sin(math.radians(t)), z) for t in range(0, 360, passo)]
    return c.face(q, "i-lobo").add(f'<polygon class="i-lobo-b" points="{c.pts(q)}"/>')


def dipolo(L):
    c = Cena(176, 166, 10.4)
    for r in (12, 8, 4):
        c.disco(0, 0, 0, r / 1, "z", "i-chao")
    _lobo(c, 0, 12, lambda t: abs(math.sin(t)))
    c.sombra(0, 0, 1.6)
    c.cilindro(0, 0, 0, 1.3, .35, "e")
    c.tubo([(0, 0, .4), (0, 0, 9.4)], 5, "m")
    # o cabo desce pelo mastro até o rádio
    c.tubo([(0, 0, 9), (.5, .5, 8), (.5, .5, 1.2), (1.4, .6, .3), (4, .4, 0), (7.6, -.6, 0), (9.4, -.6, .2), (9.6, -.6, 2.4)], 2.2, "c")
    c.tubo([(-7.3, 0, 10), (-.7, 0, 10)], 5.4, "a")
    c.caixa(-.9, -.75, 9.2, 1.8, 1.5, 1.5, "e")
    c.tubo([(.8, 0, 10), (7.3, 0, 10)], 5.4, "a")
    c.sombra(9, -.8, 1.4)
    _radio(c, 7.4, -1.4, 0, .19)
    # medida, paralela à antena
    p, q = c.p(-7.3, 0, 12.2), c.p(7.3, 0, 12.2)
    b = [c.svg(), _seta(*p, *q, duas=True)]
    for x in (-7.3, 7.3):
        u, v = c.p(x, 0, 10.6), c.p(x, 0, 12.7)
        b.append(f'<line class="i-guia" x1="{n(u[0])}" y1="{n(u[1])}" x2="{n(v[0])}" y2="{n(v[1])}"/>')
    m = c.p(0, 0, 12.2)
    b += [_txt(m[0] + 12, m[1] - 8, _t(L, "1,46 m para 98 MHz", "1.46 m for 98 MHz"), "i-n", "start")]
    d = c.p(7.3, 0, 10)
    f, t = c.p(0, 7, 0), c.p(0, -7.6, 0)
    b += [_txt(f[0] + 14, f[1] + 6, _t(L, "capta mais", "picks up most"), "i-r"), _txt(t[0] + 16, t[1] + 26, _t(L, "capta mais", "picks up most"), "i-r"),
          _txt(8, 74, _t(L, "ponta: quase nada", "tip: almost nothing"), "i-s", "start"), _txt(d[0] + 8, d[1] + 4, _t(L, "ponta: quase nada", "tip: almost nothing"), "i-s", "start")]
    # detalhe: como o cabo liga no meio
    lx, ly, r = 58, 286, 48
    cx = c.p(-.9, .75, 9.9)
    b += [f'<path class="i-guia" d="M{n(cx[0])},{n(cx[1])} L{lx + 12},{ly - r + 1}"/><circle class="i-ponta" cx="{n(cx[0])}" cy="{n(cx[1])}" r="2.4"/>',
          f'<circle class="i-lente" cx="{lx}" cy="{ly}" r="{r}"/><clipPath id="ant-lente-dipolo"><circle cx="{lx}" cy="{ly}" r="{r - 1}"/></clipPath><g clip-path="url(#ant-lente-dipolo)">',
          tubo(f"M{lx - 60},{ly - 16} H{lx - 13}", 12, "a"), tubo(f"M{lx + 13},{ly - 16} H{lx + 60}", 12, "a"),
          f'<circle class="i-m1 i-b" cx="{lx - 20}" cy="{ly - 16}" r="4.4"/><circle class="i-m1 i-b" cx="{lx + 20}" cy="{ly - 16}" r="4.4"/>',
          tubo(f"M{lx},{ly + 60} V{ly + 20}", 13, "c"), tubo(f"M{lx},{ly + 20} V{ly + 13}", 9, "m"),
          f'<path class="i-tm0" style="stroke-width:3.6" d="M{lx + 3},{ly + 14} C{lx + 8},{ly + 4} {lx + 14},{ly} {lx + 20},{ly - 14}"/><path class="i-tm1" style="stroke-width:2.2;stroke-dasharray:3 1.4" d="M{lx + 3},{ly + 14} C{lx + 8},{ly + 4} {lx + 14},{ly} {lx + 20},{ly - 14}"/>',
          f'<rect class="i-branco i-b" x="{lx - 2.6}" y="{ly + 2}" width="5.2" height="12"/>', f'<path class="i-ta1" style="stroke-width:2.2" d="M{lx},{ly + 2} C{lx - 2},{ly - 6} {lx - 12},{ly - 6} {lx - 20},{ly - 14}"/>', "</g>",
          _txt(lx + r + 10, ly - 4, _t(L, "fio do meio num lado,", "center wire on one side,"), "i-r", "start"), _txt(lx + r + 10, ly + 13, _t(L, "malha no outro", "braid on the other"), "i-r", "start")]
    return _t(L, "Um dipolo deitado em cima de um mastro: duas hastes em linha, 1,46 m de ponta a ponta, com uma caixinha no meio, de onde o cabo desce até o rádio. No chão, a figura de recepção tem a forma de um oito: capta mais de frente e de costas e quase nada pelas pontas. O detalhe mostra o cabo coaxial aberto, com o fio do meio numa haste e a malha na outra.",
              "A horizontal dipole on top of a mast: two rods in line, 1.46 m from tip to tip, with a small box in the middle, from which the cable goes down to the radio. On the ground, the reception pattern is shaped like a figure eight: it picks up most from the front and back and almost nothing from the tips. The detail shows the coaxial cable opened up, with the center wire on one rod and the braid on the other."), \
        _t(L, "Dipolo de FM", "FM dipole"), 342, "".join(b), \
        _t(L, "Dipolo para o FM comum. Deitado, ele tem direção, como mostra o oito no chão; em pé, capta de todos os lados.", "Dipole for ordinary FM. Horizontal, it is directional, as the figure eight on the ground shows; vertical, it picks up from all sides.")


# ---------------------------------------------------------------- Yagi
def _torre(c, x, y, z, h, w=1.6):
    """Uma torre de emissora, em treliça."""
    a, b = c.p(x, y, z), c.p(x, y, z + h)
    k = w * c.s
    s = f"M{n(a[0] - k)},{n(a[1])} L{n(b[0])},{n(b[1])} L{n(a[0] + k)},{n(a[1])}"
    q = 6
    for i in range(q):
        t0, t1 = i / q, (i + 1) / q
        y0, y1 = a[1] + (b[1] - a[1]) * t0, a[1] + (b[1] - a[1]) * t1
        s += f" M{n(a[0] - k * (1 - t0))},{n(y0)} L{n(a[0] + k * (1 - t1))},{n(y1)} M{n(a[0] + k * (1 - t0))},{n(y0)} L{n(a[0] - k * (1 - t1))},{n(y1)}"
    return c.add(f'<path class="i-torre" d="{s}"/>')


def _telhado(c, x, y, z, dx, dy, h, m="w", linhas=7):
    """Um telhado de duas águas, com a cumeeira ao longo de y."""
    X, Y, M, b = x + dx, y + dy, x + dx / 2, .8
    c.face([(x - b, Y + b, z), (X + b, Y + b, z), (M, Y + b, z + h)], "i-p2 i-b")
    c.face([(M, y - b, z + h), (X + b, y - b, z - .4), (X + b, Y + b, z - .4), (M, Y + b, z + h)], f"i-{m}1 i-b")
    for i in range(1, linhas):
        t = i / linhas
        c.linha([(M + (X + b - M) * t, y - b, z + h - (h + .4) * t), (M + (X + b - M) * t, Y + b, z + h - (h + .4) * t)], "i-telha")
    return c


def yagi(L):
    c = Cena(150, 214, 7.2)
    # a emissora, ao longe
    e = c.p(4, -23, 6)
    c.add(f'<path class="i-morro" d="M{n(e[0] - 66)},{n(e[1] + 24)} C{n(e[0] - 40)},{n(e[1] - 2)} {n(e[0] - 12)},{n(e[1] - 6)} {n(e[0])},{n(e[1])} C{n(e[0] + 16)},{n(e[1] + 6)} {n(e[0] + 26)},{n(e[1] + 10)} {n(e[0] + 40)},{n(e[1] + 24)} Z"/>')
    _torre(c, 4, -23, 6.4, 8.6, .9)
    topo = c.p(4, -23, 15)
    c.add(_ondas(topo[0], topo[1], 180, 1), f'<circle class="i-ponta" cx="{n(topo[0])}" cy="{n(topo[1])}" r="3"/>')
    # a casa: paredes e telhado, cortados embaixo
    c.caixa(-6, 0, 0, 14, 14, 5, "p")
    c.face([(-3, 14, 0), (0, 14, 0), (0, 14, 4), (-3, 14, 4)], "i-w3 i-b")
    c.face([(2.6, 14, 1.6), (6, 14, 1.6), (6, 14, 4), (2.6, 14, 4)], "i-g1 i-b")
    c.face([(8, 4, 1.4), (8, 9, 1.4), (8, 9, 3.9), (8, 4, 3.9)], "i-g1 i-b")
    _telhado(c, -6, 0, 5, 14, 14, 5)
    # mastro e antena
    z = 21
    c.tubo([(1, 6, 9.8), (1, 6, z)], 5, "m")
    c.tubo([(1.3, 6.4, z - 1), (1.3, 6.4, 10.4), (4, 8, 8), (8.6, 10, 4.2), (8.4, 10, 3)], 2, "c")
    # o lobo de recepção, na altura da antena, aberto para a emissora
    q = []
    for t in range(-180, 181, 6):
        a = math.radians(t)
        r = 15.4 * (.5 + .5 * math.cos(a)) ** 3.4 + 1.2 * abs(math.sin(a)) + .4
        q.append((1 + r * math.sin(a), 2 - r * math.cos(a), z))
    c.face(q, "i-lobo").add(f'<polygon class="i-lobo-b" points="{c.pts(q)}"/>')
    hastes = [(-5.4, 6.8, "m"), (-1.6, 6.9, "m"), (3.4, 7.3, "a"), (9.6, 7.7, "m")]
    for y, l, m in hastes[:2]:
        c.tubo([(1 - l, y, z + .35), (1 + l, y, z + .35)], 3.4 if m == "m" else 4.6, m)
    c.tubo([(1, -6.4, z), (1, 10.4, z)], 5, "m")
    for y, l, m in hastes[2:]:
        c.tubo([(1 - l, y, z + .35), (1 + l, y, z + .35)], 3.4 if m == "m" else 5, m)
    c.caixa(.3, 2.7, z - .3, 1.4, 1.4, 1.2, "e")
    P = lambda y, l, dz=0: c.p(1 + l, y, z + .35 + dz)
    a1, a2, a3, a4 = P(9.6, -7.7), P(3.4, 7.3), P(-1.6, 6.9), P(-5.4, 6.8)
    b = [c.svg(), _txt(topo[0] + 2, topo[1] - 12, _t(L, "emissora", "station"), "i-r"),
         _txt(12, 46, _t(L, "refletor", "reflector"), "i-r", "start"), _guia((36, 52), (a1[0] + 3, a1[1])),
         _txt(288, 230, _t(L, "dipolo", "dipole"), "i-r"), _txt(288, 246, _t(L, "aqui liga o cabo", "the cable goes here"), "i-s"), _guia((276, 218), (a2[0] - 2, a2[1] + 2)),
         _txt(308, 176, _t(L, "diretores", "directors"), "i-r"), _guia((290, 164), (a3[0], a3[1] + 1)), _guia((304, 164), (a4[0], a4[1] + 1))]
    return _t(L, "Uma Yagi num mastro, em cima do telhado de uma casa, apontada para a torre de uma emissora ao longe. Na barra há quatro hastes: atrás, o refletor, a maior; depois o dipolo, onde liga o cabo; na frente, dois diretores, menores. A mancha de recepção se estende para a frente, na direção da torre.",
              "A Yagi on a mast, on the roof of a house, pointed at a station’s tower in the distance. The boom has four rods: at the back, the reflector, the longest; then the dipole, where the cable goes; in front, two shorter directors. The reception pattern stretches forward, toward the tower."), \
        _t(L, "Yagi de FM", "FM Yagi"), 304, "".join(b), \
        _t(L, "Yagi: só o dipolo liga no cabo; as outras hastes concentram a recepção para a frente. Quanto mais diretores, mais estreita a mira.", "Yagi: only the dipole connects to the cable; the other rods focus reception forward. The more directors, the narrower the aim.")


# ---------------------------------------------------------------- qual antena para cada faixa
def _mini(tipo, x, y):
    """A antena em miniatura, numa área de 34 × 30, para o quadro das faixas."""
    t = lambda d, w=2.6, m="a": tubo(d, w, m)
    elipse = "M17,2 C24.5,2 27,8 27,12.5 C27,18 23,23 17,23 C11,23 7,18 7,12.5 C7,8 9.5,2 17,2 Z"
    f = {"telescopica": t("M9,27 L15,17", 4.6) + t("M15,17 L20.4,8.4", 3) + t("M20.4,8.4 L25,1.4", 1.7) + '<rect class="i-m2 i-b" x="5" y="25" width="8" height="5" rx="1"/>',
         "fio": t("M4,29 V3", 2.4, "m") + t("M30,29 V3", 2.4, "m") + t("M4,5 Q16,13 30,5", 2) + t("M22,8.6 C23,16 20,20 21,28", 2),
         "dipolo": t("M17,30 V14", 2.8, "m") + t("M1,8 L15,12", 3.2) + t("M19,13.2 L33,17.2", 3.2) + '<rect class="i-e2 i-b" x="13.4" y="9" width="7.2" height="7.4" rx="1.4"/>',
         "yagi": t("M15,30 V16", 2.6, "m") + t("M5,22 L30,7", 2.4, "m") + t("M1,15 L13,24", 2, "m") + t("M8,9 L22,19", 3) + t("M16,6 L28,14.6", 2, "m") + t("M22.6,2.6 L33,10", 2, "m"),
         "loop_passivo": t(elipse, 3) + '<rect class="i-e2 i-b" x="13" y="21.6" width="8" height="4.6" rx="1"/><rect class="i-e2 i-b" x="9" y="26" width="16" height="3.4" rx="1.4"/>',
         "loop_ativo": t("M17,30 V22", 2.6, "m") + t(elipse, 3) + '<rect class="i-a2 i-b" x="12.4" y="19.6" width="9.2" height="7" rx="1.2"/>',
         "miniwhip": t("M17,30 V14", 2.8, "m") + '<rect class="i-a2 i-b" x="12.8" y="1" width="8.4" height="14" rx="2.4"/><rect class="i-a1" x="14.4" y="2.6" width="2" height="10.6" rx="1"/>'}[tipo]
    return f'<g transform="translate({n(x)} {n(y)})">{f}</g>'


def mapa(L):
    colunas = _t(L, ["OL/OM", "OC ≤10", "OC >10", "FM", "VHF"], ["LW/MW", "SW ≤10", "SW >10", "FM", "VHF"])
    linhas = [("telescopica", _t(L, "Telescópica", "Telescopic"), "11122"), ("fio", _t(L, "Fio, 5 a 14 m", "Wire, 5–14 m"), "12200"),
              ("dipolo", _t(L, "Dipolo de FM", "FM dipole"), "00020"), ("yagi", _t(L, "Yagi de FM", "FM Yagi"), "00020"),
              ("loop_passivo", _t(L, "Loop passivo", "Passive loop"), "21111"), ("loop_ativo", _t(L, "Loop ativo", "Active loop"), "01200"),
              ("miniwhip", "Mini-whip", "22000")]
    xs, alt = [158, 209, 260, 303, 340], 40

    def marca(x, y, v):
        if v == "2":
            return f'<circle class="i-a2" cx="{x}" cy="{y}" r="8.6"/><path class="i-certo" d="M{x - 3.8},{y + .4} l2.8,2.9 l5,-6"/>'
        if v == "1":
            return f'<circle class="i-anel" cx="{x}" cy="{y}" r="7.6"/><path class="i-a2" d="M{x},{y - 7.6} a7.6,7.6 0 0 0 0,15.2 z"/>'
        return f'<line class="i-guia" x1="{x - 5}" y1="{y}" x2="{x + 5}" y2="{y}"/>'

    b = [_txt(x, 16, c, "i-s") for x, c in zip(xs, colunas)]
    for i, (tipo, nome, notas) in enumerate(linhas):
        y = 44 + i * alt
        b += [f'<line class="i-regua" x1="4" y1="{y - alt / 2}" x2="356" y2="{y - alt / 2}"/>', _mini(tipo, 4, y - 15.5), _txt(46, y + 4.5, nome, "i-r", "start")]
        b += [marca(x, y, v) for x, v in zip(xs, notas)]
    y = 44 + len(linhas) * alt
    b.append(f'<line class="i-regua" x1="4" y1="{y - alt / 2}" x2="356" y2="{y - alt / 2}"/>')
    for x, v, t in ((14, "2", _t(L, "boa", "good")), (76, "1", _t(L, "serve", "usable")), (146, "0", _t(L, "fraca ou não é para isso", "weak or not meant for it"))):
        b += [marca(x, y + 4, v), _txt(x + 14, y + 8.5, t, "i-s", "start")]
    desc = "; ".join(f"{nome}: " + ", ".join(f"{c} {_t(L, ('fraca', 'serve', 'boa'), ('weak', 'usable', 'good'))[int(v)]}" for c, v in zip(colunas, notas)) for _, nome, notas in linhas)
    return desc, _t(L, "Qual antena serve para cada faixa", "Which antenna suits each band"), 344, "".join(b), \
        _t(L, "Qual antena serve para cada faixa. OL/OM: ondas longas e médias. OC ≤10 e OC >10: ondas curtas abaixo e acima de 10 MHz. É um resumo das fontes desta página, não uma medição feita no DP-666.",
           "Which antenna suits each band. LW/MW: longwave and medium wave. SW ≤10 and SW >10: shortwave below and above 10 MHz. It sums up this page’s sources; it is not a measurement made on the DP-666.")


# ---------------------------------------------------------------- telescópica: o comprimento de cada uso
def _telescopica(x, base, k, cm, cheia=75):
    """A telescópica da caixa (75 cm), aberta até `cm`: conector, junta e gomos cada vez mais finos."""
    abre = min(cm, cheia)
    gomos, larg = 6, (8.6, 7.4, 6.2, 5, 3.8, 2.8)
    g = cheia / gomos
    s = (f'<rect class="i-m3 i-b" x="{n(x - 6)}" y="{n(base - 9)}" width="12" height="9" rx="1"/>' + "".join(f'<path class="i-fio" d="M{n(x + d)},{n(base - 8)} v7"/>' for d in (-3.6, -1.2, 1.2, 3.6))
         + f'<rect class="i-m2 i-b" x="{n(x - 4)}" y="{n(base - 17)}" width="8" height="8" rx="1.6"/><circle class="i-m1 i-b" cx="{n(x)}" cy="{n(base - 13)}" r="2"/>')
    pe, i = base - 17, 0
    total = abre * k - 17
    while i < gomos and total > 0.5:
        h = min(total, g * k * (75 * k - 17) / (75 * k))
        s += re.sub(r'class="(i-ta\d)"', r'class="\1 i-reto"', tubo(f"M{n(x)},{n(pe)} V{n(pe - h)}", larg[i], "a"))
        s += f'<path class="i-ta0" style="stroke-width:1.2" d="M{n(x - larg[i] / 2)},{n(pe - h)} h{n(larg[i])}"/>'
        pe -= h; total -= h; i += 1
    s += f'<rect class="i-a3 i-b" x="{n(x - 3.4)}" y="{n(pe - 4)}" width="6.8" height="5" rx="1.6"/>'
    if cm > cheia:   # o que falta à antena da caixa
        s += f'<path class="i-falta" d="M{n(x)},{n(pe - 6)} V{n(base - cm * k)}"/>'
    return s


def _icone(nome, x, y):
    """Figurinhas de 24 × 20 que dizem o uso: emissora, avião, rádio de mão e navio."""
    f = {"torre": '<path class="i-torre" d="M7,20 L12,5 L17,20 M9,14 h6 M8,17 h8 M10.4,10 h3.2"/><path class="i-torre" d="M8,2 a5.6,5.6 0 0 0 0,6 M16,2 a5.6,5.6 0 0 1 0,6"/>',
         "aviao": '<path class="i-e2" d="M1,12.6 L10,10.6 L10.6,2.4 Q12,-.4 13.4,2.4 L14,10.6 L23,12.6 V14.6 L14,13.8 L13.4,18 L16,19.6 V20.6 L12,20 L8,20.6 V19.6 L10.6,18 L10,13.8 L1,14.6 Z"/>',
         "mao": '<path class="i-e2" d="M8,8 H16 Q17,8 17,9 V20 Q17,21 16,21 H8 Q7,21 7,20 V9 Q7,8 8,8 Z M8.4,0 h2 V8 h-2 Z"/><rect class="i-tela" x="9" y="10" width="6" height="3.4"/>',
         "navio": '<path class="i-e2" d="M1,14 H23 L20,20.6 H4 Z M6,10 H17 V13 H6 Z M9,6 H14 V9.2 H9 Z M11,1 h1.4 V6 H11 Z"/>'}[nome]
    return f'<g transform="translate({n(x - 12)} {n(y)})">{f}</g>'


def medidas(L):
    usos = [(_t(L, "FM estend.", "Ext. FM"), 82, "torre"), ("FM", 98, "torre"), (_t(L, "Aviação", "Aviation"), 125, "aviao"), (_t(L, "2 metros", "2 meters"), 146, "mao"), (_t(L, "Navios", "Ships"), 157, "navio")]
    base, k = 236, 2.2
    b = []
    for cm in range(0, 100, 10):   # a régua, com uma linha a cada 10 cm
        y = base - cm * k
        b.append(f'<line class="i-regua" x1="34" y1="{n(y)}" x2="352" y2="{n(y)}"/>')
        if cm % 20 == 0:
            b.append(_txt(28, y + 4, f"{cm}", "i-s", "end"))
    b.append(_txt(8, base - 95 * k - 4, "cm", "i-s", "start"))
    y = base - 75 * k
    b.append(f'<line class="i-lobo-b" x1="34" y1="{n(y)}" x2="352" y2="{n(y)}"/>')
    partes = []
    for i, (nome, mhz, ic) in enumerate(usos):
        x, cm = 66 + i * 64, round(7495 / mhz)
        b += [f'<ellipse class="i-sombra" cx="{x}" cy="{base + 1}" rx="13" ry="3"/>', _telescopica(x, base, k, cm),
              _txt(x, base - cm * k - 10, f"{cm} cm", "i-n"), _icone(ic, x, base + 12), _txt(x, base + 50, nome, "i-r"), _txt(x, base + 66, f"{mhz} MHz", "i-s")]
        partes.append(f"{nome}, {mhz} MHz: {cm} cm")
    b += [_txt(352, y - 8, _t(L, "toda aberta, a da caixa: 75 cm", "the one in the box: 75 cm"), "i-s", "end")]
    return "; ".join(partes), _t(L, "Comprimento da telescópica para cada uso", "Telescopic length for each use"), 310, "".join(b), \
        _t(L, "Até onde abrir a telescópica em cada uso, em escala: um quarto de onda, ou 75 dividido pela frequência em MHz, em metros. No FM estendido, a da caixa fica um pouco curta, mas serve.",
           "How far to extend the telescopic antenna for each use, to scale: a quarter wave, or 75 divided by the frequency in MHz, in meters. On extended FM, the one in the box is a little short, but it works.")


# ---------------------------------------------------------------- loop passivo
def loop_passivo(L):
    c = Cena(156, 134, 4.7)
    # mesa
    _mesa(c, 0, 0, 44, 22, 9)
    z = 9
    # cabo até o topo do rádio
    X, Y = 15, 9
    c.tubo(_curva((X + 1, Y, z + 1), (X + 6, Y - 2, z - .2), (X + 14, Y - 6, z), (39.4, 5.6, z + 2)) + _curva((39.4, 5.6, z + 2), (39.6, 5, z + 9), (39.8, 6.4, z + 12.6), (39.8, 9.6, z + 9)), 2.4, "c")
    _radio(c, 29, 8, z, .8)
    c.cilindro(39.8, 9.6, z + 7.2, .7, 1.4, "m")
    c.tubo(_curva((39.75, 6.4, z + 10.6), (39.8, 8, z + 11.6), (39.8, 9.6, z + 11.4), (39.8, 9.6, z + 8.8)), 2.4, "c")
    # base e aro
    c.cilindro(X, Y, z, 3, .8, "e")
    c.caixa(X - 1.6, Y - .9, z + .8, 3.2, 1.8, 2.2, "e")
    c.aro(X, Y, z + 13, 10, "y", 5.4, "a", 4, 356)
    c.caixa(X - 1, Y - .6, z + 22.2, 2, 1.2, 1.6, "e")
    b = [c.svg()]
    # medida do aro
    p, q = c.p(X - 9.2, Y, z + 13), c.p(X + 9.2, Y, z + 13)
    b += [_seta(*p, *q, duas=True), _txt((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - 8, _t(L, "60 cm", "60 cm"), "i-n")]
    # a beirada aponta para a emissora; a face, para o ruído
    e = c.p(X - 12.4, Y, z + 13)
    b += [_ondas(e[0] - 38, e[1] - 20, 30, .95), _seta(e[0] - 14, e[1] - 8, e[0] - 1, e[1] - .6, "i-onda"), _txt(8, 14, _t(L, "emissora", "station"), "i-r", "start"), _txt(8, 30, _t(L, "pela beirada", "from the edge"), "i-s", "start")]
    f = c.p(X, Y + 1, z + 9)
    u, v = 52, 244
    b += [f'<path class="i-m1 i-b" d="M{u - 9},{v - 16} A12,12 0 1 1 {u + 9},{v - 16} L{u + 6},{v - 8} H{u - 6} Z"/><rect class="i-e2 i-b" x="{u - 6}" y="{v - 8}" width="12" height="9" rx="1.5"/>',
          _raio(u - 38, v - 18, .62), _raio(u + 20, v - 18, .62),
          f'<path class="i-ruido" style="stroke-dasharray:3 5" d="M{u + 14},{v - 38} L{n(f[0] - 4)},{n(f[1] + 14)}"/>']
    mx, my = (u + 14 + f[0] - 4) / 2, (v - 38 + f[1] + 14) / 2
    b += [f'<circle class="i-lente" cx="{n(mx)}" cy="{n(my)}" r="10"/><path class="i-nao" d="M{n(mx - 4)},{n(my - 4)} l8,8 M{n(mx + 4)},{n(my - 4)} l-8,8"/>',
          _txt(8, 270, _t(L, "ruído: aponte a face", "noise: point the face"), "i-r", "start"), _txt(8, 286, _t(L, "do aro para ele", "of the loop at it"), "i-s", "start")]
    # girar
    g = c.p(X, Y, z + 26.6)
    b += [f'<path class="i-guia" style="stroke-width:1.8" d="M{n(g[0] - 20)},{n(g[1] + 2)} A20,7.5 0 0 1 {n(g[0] + 20)},{n(g[1] + 2)}"/>', f'<polygon class="i-ponta" points="{n(g[0] + 23)},{n(g[1] + 9)} {n(g[0] + 15)},{n(g[1] + 3)} {n(g[0] + 24)},{n(g[1])}"/>',
          _txt(g[0] + 32, g[1] + 6, _t(L, "gire até o ruído sumir", "turn until noise drops"), "i-r", "start"),
          _txt(352, 270, _t(L, "ligado por cabo", "connected by cable"), "i-r", "end"), _txt(352, 286, _t(L, "ao topo do rádio", "to the top of the radio"), "i-s", "end")]
    return _t(L, "Em cima de uma mesa, um aro em pé de 60 cm numa base, ligado por cabo ao topo do rádio. A beirada do aro aponta para a emissora. Do lado da face há uma lâmpada que faz ruído, e um xis mostra que esse ruído não entra. Uma seta em cima indica que o aro gira.",
              "On a table, an upright 60 cm loop on a base, connected by cable to the top of the radio. The edge of the loop points at the station. On the side of its face there is a lamp that makes noise, and a cross shows that this noise does not get in. An arrow on top shows that the loop turns."), \
        _t(L, "Loop passivo", "Passive loop"), 298, "".join(b), \
        _t(L, "Loop passivo, para ondas médias e curtas. Girar o aro é metade do trabalho: ele capta pelas beiradas e anula o que vem de frente para a face.",
           "Passive loop, for medium wave and shortwave. Turning it is half the job: it picks up from the edges and cancels what comes straight at its face.")


# ---------------------------------------------------------------- loop ativo
def loop_ativo(L):
    c = Cena(172, 128, 4.8)
    c.caixa(-1, -1, -1.6, 41, 20, 1.6, "f")
    c.caixa(-1, 19, -2.6, 41, 13, 1.6, "f")
    # sala: as duas paredes do fundo, um quadro, a mesa
    _parede(c, -1, -1, 1, 20, 21)
    _parede(c, 0, -1, 40, 1, 21)
    _mesa(c, 14, 1, 25, 9, 7.6)
    z = 7.6
    # sobre a mesa: bateria USB, injetor e rádio, ligados
    _radio(c, 28, 3, z, .66)
    c.cilindro(37.2, 4, z + 5.9, .55, 1, "m")
    c.tubo(_curva((23.4, 5, z + 1), (26, 2.4, z), (36.6, 0.8, z + 12), (37.2, 4, z + 7)), 2, "c")
    c.caixa(15.6, 6.8, z, 3.4, 2, .9, "m")
    c.tubo(_curva((18.4, 6.4, z + .4), (19, 5.6, z + .2), (19.4, 5.4, z + .2), (20.4, 5.4, z + .6)), 1.6, "c")
    c.caixa(20, 4, z, 3.8, 2.6, 1.6, "e")
    inj = c.p(21.9, 6.6, z + 1.2)
    bat = c.p(17.3, 8.8, z + .4)
    # o cabo que vem de fora, pelo chão da sala, até o injetor
    c.tubo(_curva((20, 19, .1), (20, 14, .1), (18.6, 12, .1), (18.6, 10.4, .3)) + [(18.6, 10.3, z - .6)] + _curva((18.6, 10.2, z + .1), (19, 8, z + .6), (20.4, 7.6, z + .4), (21.4, 6.6, z + .7)), 2, "c")
    # a parede da varanda, cortada baixa, com a porta aberta
    c.caixa(-1, 18, 0, 13, 1, 4, "p")
    c.caixa(27, 18, 0, 13, 1, 4, "p")
    c.face([(11.6, 18.6, 0), (11.6, 28, 0), (11.6, 28, 15), (11.6, 18.6, 15)], "i-porta i-b")
    # varanda: o mastro preso na grade, o aro e o cabo
    c.tubo(_curva((6, 29.6, 5), (6.4, 28, -1.6), (13, 27, -1), (17, 24, -1)) + _curva((17, 24, -1), (19.6, 22, -1), (20, 20.4, -1), (20, 19, .1)), 2, "c")
    g = 31
    for x in (0, 8, 16, 24, 32, 39):
        c.tubo([(x, g, -1), (x, g, 6.4)], 2, "m")
    for h in (1.6, 4, 6.4):
        c.tubo([(0, g, h), (39, g, h)], 2.2 if h > 6 else 1.4, "m")
    c.tubo([(6, 30.2, -1), (6, 30.2, 12)], 4, "m")
    c.caixa(5.3, 29.8, 4.2, 1.4, 1.6, .7, "e")
    c.aro(6, 30.2, 20.6, 7, "y", 4.4, "a", 6, 354)
    c.caixa(4.7, 29.4, 11.6, 2.6, 1.6, 2.6, "a")
    amp, aro, rad = c.p(6, 31, 12.4), c.p(6 - 7 * .8, 30.2, 20.6 + 7 * .6), c.p(33, 4, z + 6)
    b = [c.svg(),
         _txt(8, 30, _t(L, "aro de aço", "steel loop"), "i-r", "start"), _guia((34, 36), (aro[0], aro[1])),
         _txt(198, 78, "USB, 5 V", "i-r"), _guia((200, 84), (bat[0], bat[1] - 1)),
         _txt(262, 20, _t(L, "injetor", "injector"), "i-r"), _guia((258, 26), (inj[0], inj[1] - 5)),
         _txt(328, 44, _t(L, "rádio", "radio"), "i-r"), _guia((324, 50), (rad[0], rad[1])),
         _txt(8, 262, _t(L, "amplificador", "amplifier"), "i-r", "start"), _guia((30, 249), (amp[0] - 3, amp[1] + 2)),
         _txt(8, 292, _t(L, "varanda", "balcony"), "i-r", "start"), _txt(8, 308, _t(L, "o aro fica fora de casa", "the loop stays outside"), "i-s", "start")]
    return _t(L, "Um apartamento em corte. Na varanda, um aro de aço num mastro preso à grade, com o amplificador embaixo dele. O cabo desce, entra pela porta e vai até a mesa da sala, onde passa pelo injetor, alimentado por uma bateria USB de 5 V. Do injetor, outro cabo vai ao topo do rádio.",
              "A cutaway apartment. On the balcony, a steel loop on a mast fixed to the railing, with the amplifier below it. The cable goes down, comes in through the door and reaches the table in the living room, where it passes through the injector, fed by a 5 V USB battery. From the injector, another cable goes to the top of the radio."), \
        _t(L, "Loop ativo", "Active loop"), 320, "".join(b), \
        _t(L, "Loop ativo, como o MLA-30+, numa varanda. A ordem importa: aro, injetor, rádio. A saída do injetor marcada para o receptor é a única que vai ao rádio.",
           "Active loop, such as the MLA-30+, on a balcony. The order matters: loop, injector, radio. The injector output marked for the receiver is the only one that goes to the radio.")


# ---------------------------------------------------------------- mini-whip
def _arvore(c, x, y, h, r):
    c.sombra(x, y, r * .9)
    c.tubo([(x, y, 0), (x, y, h * .66)], 3.4, "m")
    a, b = c.p(x, y, h * .72)
    k = r * c.s
    c.add(f'<path class="i-w1 i-b" d="M{n(a - k)},{n(b + k * .5)} a{n(k * .62)},{n(k * .62)} 0 0 1 {n(k * .2)},{n(-k * 1.05)} a{n(k * .66)},{n(k * .66)} 0 0 1 {n(k * 1.6)},0 a{n(k * .62)},{n(k * .62)} 0 0 1 {n(k * .2)},{n(k * 1.05)} Z"/>',
          f'<path class="i-w2" d="M{n(a - k * .1)},{n(b + k * .5)} a{n(k * .5)},{n(k * .5)} 0 0 0 {n(k * .7)},{n(-k * .9)} a{n(k * .62)},{n(k * .62)} 0 0 1 {n(k * .4)},{n(k * .9)} Z"/>')


def miniwhip(L):
    c = Cena(196, 116, 5)
    c.caixa(-2, -3, -1.2, 32, 42, 1.2, "f")
    # casa, ao fundo e à direita
    c.face([(12, 2, .02), (30, 2, .02), (30, 17, .02), (12, 17, .02)], "i-sombra")
    _arvore(c, 4, 1, 14, 3.6)
    c.caixa(12, 0, 0, 14, 14, 8, "p")
    c.face([(14, 14, 0), (17, 14, 0), (17, 14, 6), (14, 14, 6)], "i-w3 i-b")
    c.face([(20, 14, 2.6), (24, 14, 2.6), (24, 14, 6), (20, 14, 6)], "i-tela i-b")
    c.face([(26, 4, 2.6), (26, 10, 2.6), (26, 10, 6), (26, 4, 6)], "i-g1 i-b")
    _telhado(c, 12, 0, 8, 14, 14, 6)
    jan = c.p(22, 14, 4.2)
    # o mastro, longe da casa
    x, y, z = 3, 32, 27
    c.sombra(x, y, 2.4)
    for q in ((x - 5, y + 4), (x + 7, y + 2), (x - 2, y - 8)):
        c.linha([(x, y, 17), (*q, 0)], "i-fio")
    # o cabo: pelo mastro, pelo chão, até a janela
    c.tubo([(x, y, 0), (x, y, z)], 4.6, "m")
    c.tubo([(x + .5, y + .5, z - .4), (x + .5, y + .5, 1.6)] + _curva((x + .5, y + .5, 1.6), (x + .6, y + .4, -.6), (x + 6, y - 3, .1), (x + 11, y - 8, .1)) + _curva((x + 11, y - 8, .1), (x + 17, y - 14, .1), (21.6, 15, -.4), (21.8, 14.2, 2.8)), 2, "c")
    c.cilindro(x, y, z, 1.25, 6.4, "a")
    c.cilindro(x, y, z + 6.4, 1.35, .7, "a")
    caixa = c.p(x + 1, y + 1, z + 4)
    b = [c.svg()]
    p, q = c.p(6, 35, 0), c.p(24, 17, 0)
    b += [_seta(p[0], p[1] + 3, q[0], q[1] + 3, duas=True), _txt((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + 20, _t(L, "longe da casa", "far from the house"), "i-n"),
          _txt(caixa[0] + 14, caixa[1] - 14, _t(L, "mini-whip, no alto", "mini-whip, up high"), "i-r", "start"), _txt(caixa[0] + 14, caixa[1] + 2, _t(L, "ao ar livre", "in the open air"), "i-s", "start")]
    # dentro de casa: bateria ou fonte, injetor e rádio
    lx, ly, lw, lh = 178, 252, 176, 86
    b += [f'<path class="i-guia" d="M{n(jan[0])},{n(jan[1])} L{lx + 88},{ly}"/><circle class="i-ponta" cx="{n(jan[0])}" cy="{n(jan[1])}" r="2.4"/><rect class="i-lente" x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="10"/>']
    d = Cena(lx + 38, ly + 20, 3.4)
    d.tubo(_curva((6.4, 5, .6), (8, 4, .1), (9, 3, .1), (10.6, 1.4, .8)), 2, "c")
    d.caixa(0, 3, 0, 5, 3.4, 3.4, "m")
    d.caixa(9.6, -2.2, 0, 6.4, 4.4, 2.8, "e")
    d.tubo(_curva((16, 0, 1), (18, -1, .1), (18, -4, .1), (20.4, -6, .6)), 2, "c")
    _radio(d, 20, -9.6, 0, .82)
    b += [d.svg(), _txt(lx + 10, ly + lh - 9, _t(L, "energia", "power"), "i-s", "start"), _txt(lx + 82, ly + lh - 9, _t(L, "injetor", "injector"), "i-s"), _txt(lx + lw - 20, ly + lh - 9, _t(L, "rádio", "radio"), "i-s", "end")]
    return _t(L, "Um quintal com uma casa. Longe dela, um mastro alto sustenta a mini-whip, uma antena pequena dentro de um tubo. O cabo desce pelo mastro, corre pelo chão e entra pela janela. Um quadro mostra o que fica dentro de casa: a bateria ou fonte, o injetor e o rádio, ligados em sequência.",
              "A yard with a house. Far from it, a tall mast holds the mini-whip, a small antenna inside a tube. The cable goes down the mast, runs along the ground and enters through the window. A panel shows what stays indoors: the battery or supply, the injector and the radio, connected in sequence."), \
        "Mini-whip", 344, "".join(b), \
        _t(L, "Mini-whip, para ondas longas, médias e curtas baixas. É a altura e a distância da casa que fazem ela funcionar.",
           "Mini-whip, for longwave, medium wave and lower shortwave. Height and distance from the house are what make it work.")


# ---------------------------------------------------------------- conectores
def _rosca(c, x0, x1, r, m="m", passo=.75):
    """Um cano com rosca, ao longo de x: discos que alternam de tamanho."""
    x, i = x0, 0
    while x < x1:
        c.disco(x, 0, 0, r if i % 2 else r * .9, "x", f"i-{m}2 i-b")
        x += passo; i += 1
    c.disco(x1, 0, 0, r * .96, "x", f"i-{m}1 i-b")


def _porca(c, x0, x1, r, m="m"):
    """Uma porca sextavada ao longo de x."""
    v = [(r * math.cos(math.radians(60 * i)), r * math.sin(math.radians(60 * i))) for i in range(6)]
    c.face([(x0, *q) for q in v], f"i-{m}3 i-b")
    lados = sorted(range(6), key=lambda i: math.cos(math.radians(60 * i + 30)) + math.sin(math.radians(60 * i + 30)))
    for i in lados:
        a, b, t = v[i], v[(i + 1) % 6], math.radians(60 * i + 30)
        tom = 1 if math.sin(t) > .9 else 2 if math.cos(t) > 0 and math.sin(t) > -.1 else 3
        c.face([(x0, *a), (x1, *a), (x1, *b), (x0, *b)], f"i-{m}{tom} i-b")
    c.face([(x1, *q) for q in v], f"i-{m}1 i-b")


def _cano(c, x0, x1, r, m):
    """Um cano liso ao longo de x, com luz em cima e sombra embaixo."""
    (ax, ay), (bx, by), k = c.p(x0, 0, 0), c.p(x1, 0, 0), 1.2247 * r * c.s
    ux, uy = .5, -C30   # do eixo para a borda de cima
    c.disco(x0, 0, 0, r, "x", f"i-{m}3 i-b")
    for t0, t1, tom in ((-1, 1, 2), (.35, .75, 1), (-1, -.35, 3)):
        q = [(ax + ux * k * t0, ay + uy * k * t0), (bx + ux * k * t0, by + uy * k * t0), (bx + ux * k * t1, by + uy * k * t1), (ax + ux * k * t1, ay + uy * k * t1)]
        c.add(f'<polygon class="i-{m}{tom}{" i-b" if tom == 2 else ""}" points="' + " ".join(f"{n(a)},{n(b)}" for a, b in q) + '"/>')
    c.disco(x1, 0, 0, r, "x", f"i-{m}1 i-b")


def _macho(c, pino):
    """A ponta de um SMA macho, com pino, ou de um RP-SMA macho, com furo."""
    _porca(c, -5, 0, 4.4)
    c.disco(0, 0, 0, 3.4, "x", "i-furo")
    c.disco(-.7, 0, 0, 2.3, "x", "i-branco")
    if pino:
        c.tubo([(-.7, 0, 0), (1.5, 0, 0)], 4.6, "a")
    else:
        c.disco(-.7, 0, 0, 1.15, "x", "i-m2 i-b")
        c.disco(-.7, 0, 0, .7, "x", "i-furo")


def conexoes(L):
    b = []
    cols = (60, 180, 300)
    # no rádio: SMA fêmea, saindo de um pedaço da tampa
    c = Cena(cols[0] - 12, 66, 4.7)
    c.caixa(-2.4, -5, -5.4, 2.4, 10, 10.6, "e")
    _porca(c, 0, 1.2, 4.3)
    _rosca(c, 1.2, 8.4, 3.2)
    c.disco(8.4, 0, 0, 2.2, "x", "i-branco i-b")
    c.disco(8.4, 0, 0, 1.15, "x", "i-m2 i-b")
    c.disco(8.4, 0, 0, .7, "x", "i-furo")
    b.append(c.svg())
    # antena certa: SMA macho, com pino
    c = Cena(cols[1] + 14, 76, 4.7)
    _cano(c, -15, -9, 1.5, "a")
    _cano(c, -9, -5, 2.4, "m")
    _macho(c, True)
    b.append(c.svg())
    # antena de roteador: RP-SMA macho, com furo
    c = Cena(cols[2] + 14, 76, 4.7)
    _cano(c, -15, -9, 2.3, "e")
    _cano(c, -9, -5, 2.7, "e")
    _macho(c, False)
    b.append(c.svg())
    tit = _t(L, [("No rádio", "SMA fêmea", "furo no meio"), ("Antena certa", "SMA macho", "pino no meio"), ("De roteador Wi-Fi", "RP-SMA macho", "sem pino: não liga")],
             [("On the radio", "SMA female", "hole in the middle"), ("Right antenna", "SMA male", "pin in the middle"), ("From a Wi-Fi router", "RP-SMA male", "no pin: no contact")])
    for x, (t1, t2, t3) in zip(cols, tit):
        b += [_txt(x, 14, t1, "i-r"), _txt(x, 130, t2, "i-n"), _txt(x, 146, t3, "i-s")]
    b += [f'<path class="i-ok" d="M{cols[1] + 34},96 l6,7 l12,-15"/>', f'<path class="i-nao" d="M{cols[2] + 36},90 l13,13 M{cols[2] + 49},90 l-13,13"/>']
    # adaptadores
    b += ['<line class="i-regua" x1="4" y1="164" x2="356" y2="164"/>', _txt(180, 184, _t(L, "Cabo com outro conector? Use um adaptador:", "Cable with another connector? Use an adapter:"), "i-r")]
    for x, tipo in ((92, "BNC"), (268, "F")):
        c = Cena(x + 4, 232, 4.1)
        # a ponta SMA macho, vista por trás
        _porca(c, -11, -6, 4.2)
        _cano(c, -6, -3.4, 2.6, "m")
        if tipo == "BNC":
            _cano(c, -3.4, -2, 4.4, "m")
            _cano(c, -2, 6, 3.5, "m")
            c.caixa(3.4, -.5, 3.2, 1, 1, 1.1, "m")
            c.caixa(3.4, 3.2, -.5, 1, 1.1, 1, "m")
        else:
            _porca(c, -3.4, -1.4, 4.4)
            _rosca(c, -1.4, 6, 3.5)
        c.disco(6, 0, 0, 2.7, "x", "i-branco i-b")
        c.disco(6, 0, 0, .8, "x", "i-furo")
        b += [c.svg(), _txt(x, 286, _t(L, f"SMA macho / {tipo} fêmea", f"SMA male / {tipo} female"), "i-n"),
              _txt(x, 302, _t(L, "cabo de scanner ou rádio" if tipo == "BNC" else "cabo de antena de TV", "scanner or radio cable" if tipo == "BNC" else "TV antenna cable"), "i-s")]
    return _t(L, "Em cima, três conectores vistos de perto. No rádio, SMA fêmea: rosca por fora e furo no meio. Na antena certa, SMA macho: porca por fora e um pino no meio. Na antena de roteador Wi-Fi, RP-SMA macho: a porca é igual, mas no lugar do pino há um furo, e o contato não se faz. Embaixo, dois adaptadores: de SMA macho para BNC fêmea e de SMA macho para F fêmea.",
              "At the top, three connectors up close. On the radio, SMA female: thread outside and a hole in the middle. On the right antenna, SMA male: a nut outside and a pin in the middle. On a Wi-Fi router antenna, RP-SMA male: the nut is the same, but there is a hole instead of the pin, and no contact is made. At the bottom, two adapters: SMA male to BNC female and SMA male to F female."), \
        _t(L, "Conector da antena", "Antenna connector"), 312, "".join(b), \
        _t(L, "Olhe o meio do conector antes de comprar: a antena para o DP-666 precisa ter o pino.", "Look at the middle of the connector before buying: an antenna for the DP-666 must have the pin.")


DESENHOS = {"mapa": mapa, "fio": fio, "dipolo": dipolo, "yagi": yagi, "medidas": medidas, "loop_passivo": loop_passivo, "loop_ativo": loop_ativo, "miniwhip": miniwhip, "conexoes": conexoes}


def _sem_estilo(corpo):
    """As classes do desenho que não têm regra em ilustracoes.css: sem ela, a peça sai preta."""
    usadas = {c for lista in re.findall(r'class="([^"]+)"', corpo) for c in lista.split()}
    return sorted(c for c in usadas if not re.search(rf"\.{re.escape(c)}(?![\w-])", ESTILO))


def desenho(nome, lang):
    desc, titulo, h, corpo, legenda = DESENHOS[nome](lang)
    if _sem_estilo(corpo):
        raise SystemExit(f"Desenho {nome}: classes sem regra em ilustracoes.css: {', '.join(_sem_estilo(corpo))}")
    i = f"fig-ant-{nome.replace('_', '-')}"
    svg = (f'<svg class="diagram ant" viewBox="0 0 {W} {h}" role="img" aria-labelledby="{i} {i}-d">'
           f'<title id="{i}">{escape(titulo)}</title><desc id="{i}-d">{escape(desc)}</desc>{corpo}</svg>')
    return figure(svg, legenda, wide=False).replace('class="figure"', 'class="figure figure-ant"', 1)
