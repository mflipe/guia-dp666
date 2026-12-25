"""Os desenhos da página Antenas, em SVG próprio, coloridos pelas variáveis de tema da página.

Em todos, o que está na cor de destaque é a antena; o resto (rádio, cabo, casa) fica em cinza. Cada desenho tem uma
versão só, de 340 unidades de largura, que serve no celular e no computador: assim os textos, de 12 unidades ou mais,
ficam acima dos mínimos do HIG conferidos em testes/diretrizes.mjs. O rádio é uma caixa genérica, de propósito.

No texto da página, <!--ANTENA:nome--> vira a figura."""
from diagrams import _line, _path, _svg, _text, figure

W = 340


def _t(lang, pt, en):
    return en if lang == "en" else pt


def _caixa(x, y, w, h, s):
    return f'<rect class="d-box a-traco" x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/>' + _text(x + w / 2, y + h / 2 + 4.5, s, "d-sub")


def _cota(x1, y1, x2, y2):
    """Linha de medida, com seta nas duas pontas."""
    return f'<line class="d-line" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" marker-start="url(#d-arrow)" marker-end="url(#d-arrow)"/>'


def _ant(d, extra=""):
    return f'<path class="a-ant{extra}" d="{d}"/>'


def _haste(x, base, topo):
    """Uma telescópica: três gomos cada vez mais finos e a ponta."""
    g = (base - topo) / 3
    return "".join(f'<line class="a-ant" style="stroke-width:{w}" x1="{x}" y1="{base - i * g:.1f}" x2="{x}" y2="{base - (i + 1) * g:.1f}"/>'
                   for i, w in enumerate((5, 3.4, 2))) + f'<circle class="d-acc-fill" cx="{x}" cy="{topo}" r="3"/>'


# ---------------------------------------------------------------- qual antena para cada faixa
def mapa(L):
    colunas = _t(L, ["OL/OM", "OC ≤10", "OC >10", "FM", "VHF"], ["LW/MW", "SW ≤10", "SW >10", "FM", "VHF"])
    linhas = [(_t(L, "Telescópica", "Telescopic"), "11122"), (_t(L, "Fio de 5 a 14 m", "5 to 14 m wire"), "12200"),
              (_t(L, "Dipolo de FM", "FM dipole"), "00020"), (_t(L, "Yagi de FM", "FM Yagi"), "00020"),
              (_t(L, "Loop passivo", "Passive loop"), "21111"), (_t(L, "Loop ativo", "Active loop"), "01200"),
              (_t(L, "Mini-whip", "Mini-whip"), "22000")]
    xs = [136, 186, 236, 279, 317]

    def marca(x, y, n):
        if n == "2":
            return f'<circle class="d-acc-fill" cx="{x}" cy="{y}" r="8"/>'
        if n == "1":
            return f'<circle class="a-anel" cx="{x}" cy="{y}" r="7"/><path class="d-acc-fill" d="M{x},{y - 7} a7,7 0 0 0 0,14 z"/>'
        return f'<line class="d-line" x1="{x - 5}" y1="{y}" x2="{x + 5}" y2="{y}"/>'

    b = [_text(x, 18, c, "d-lbl") for x, c in zip(xs, colunas)]
    for i, (nome, notas) in enumerate(linhas):
        y = 46 + i * 32
        b.append(f'<line class="a-regua" x1="4" y1="{y - 16}" x2="336" y2="{y - 16}"/>')
        b.append(_text(4, y + 4.5, nome, "d-title", "start"))
        b += [marca(x, y, n) for x, n in zip(xs, notas)]
    y = 46 + len(linhas) * 32
    b.append(f'<line class="a-regua" x1="4" y1="{y - 16}" x2="336" y2="{y - 16}"/>')
    for x, n, s in ((14, "2", _t(L, "boa", "good")), (74, "1", _t(L, "serve", "usable")), (142, "0", _t(L, "fraca ou não é para isso", "weak or not meant for it"))):
        b += [marca(x, y + 8, n), _text(x + 14, y + 12.5, s, "d-sub", "start")]
    desc = "; ".join(f"{nome}: " + ", ".join(f"{c} {_t(L, ('fraca', 'serve', 'boa'), ('weak', 'usable', 'good'))[int(n)]}" for c, n in zip(colunas, notas)) for nome, notas in linhas)
    return desc, _t(L, "Qual antena serve para cada faixa", "Which antenna suits each band"), 288, "".join(b), \
        _t(L, "Qual antena serve para cada faixa. OL/OM: ondas longas e médias. OC ≤10 e OC >10: ondas curtas abaixo e acima de 10 MHz. É um resumo das fontes desta página, não uma medição feita no DP-666.",
           "Which antenna suits each band. LW/MW: longwave and medium wave. SW ≤10 and SW >10: shortwave below and above 10 MHz. It sums up this page’s sources; it is not a measurement made on the DP-666.")


# ---------------------------------------------------------------- telescópica: o comprimento de cada uso
def medidas(L):
    usos = [(_t(L, "eFM", "eFM"), 82), ("FM", 98), (_t(L, "Aviação", "Aviation"), 125), (_t(L, "2 metros", "2 meters"), 146), (_t(L, "Navios", "Ships"), 157)]
    base, k = 180, 1.6
    b = [f'<line class="d-dash" x1="6" y1="{base - 75 * k}" x2="334" y2="{base - 75 * k}"/>',
         _text(334, base - 75 * k - 8, _t(L, "a que vem na caixa: 75 cm", "the one in the box: 75 cm"), "d-sub", "end"),
         f'<line class="d-line" x1="6" y1="{base + 8}" x2="334" y2="{base + 8}"/>']
    partes = []
    for i, (nome, mhz) in enumerate(usos):
        x, cm = 38 + i * 66, round(7495 / mhz)
        topo = base - cm * k
        b += [_haste(x, base, topo), f'<rect class="a-conector" x="{x - 5}" y="{base}" width="10" height="8"/>',
              _text(x, topo - 9, f"{cm} cm", "d-num"),
              _text(x, base + 28, nome, "d-title"), _text(x, base + 45, f"{mhz} MHz", "d-lbl")]
        partes.append(f"{nome}, {mhz} MHz: {cm} cm")
    return "; ".join(partes), _t(L, "Comprimento da telescópica para cada uso", "Telescopic length for each use"), 234, "".join(b), \
        _t(L, "O comprimento da telescópica para cada uso, em escala: um quarto de onda, ou 75 dividido pela frequência em MHz, em metros. eFM é o FM estendido.",
           "The telescopic antenna’s length for each use, to scale: a quarter wave, or 75 divided by the frequency in MHz, in meters. eFM is extended FM.")


# ---------------------------------------------------------------- fio no alto do cômodo
def fio(L):
    b = ['<rect class="a-casa" x="8" y="12" width="324" height="196" rx="3"/>',
         '<rect class="a-casa" x="30" y="76" width="66" height="66"/>', _line(63, 76, 63, 142, "a-casa"), _line(30, 109, 96, 109, "a-casa"),
         _line(212, 172, 318, 172, "a-casa"), _line(222, 172, 222, 208, "a-casa"), _line(308, 172, 308, 208, "a-casa"),
         _ant("M22,30 H272 V98"), _line(272, 98, 272, 142), f'<circle class="d-acc-fill" cx="272" cy="98" r="4"/>',
         _caixa(244, 142, 56, 30, _t(L, "rádio", "radio")),
         _text(148, 50, _t(L, "fio encapado, 5 a 14 m, no alto", "insulated wire, 5 to 14 m, up high"), "d-title"),
         _text(262, 102, _t(L, "garra jacaré", "alligator clip"), "d-sub", "end"), _text(262, 126, _t(L, "telescópica", "telescopic"), "d-sub", "end"),
         _path("M34,178 l6,-8 l4,12 l6,-14 l4,14 l6,-8", "d-line"),
         _text(70, 180, _t(L, "LED e carregador:", "LED and charger:"), "d-sub", "start"), _text(70, 196, _t(L, "longe do rádio", "far from the radio"), "d-sub", "start")]
    return _t(L, "Um cômodo visto de frente: o fio corre rente ao teto, desce até a telescópica do rádio e se prende nela com uma garra jacaré. Lâmpada LED e carregador ficam do outro lado.",
              "A room seen from the front: the wire runs along the ceiling, comes down to the radio’s telescopic antenna and is held by an alligator clip. LED lamp and charger stay on the other side."), \
        _t(L, "Fio no alto do cômodo", "Wire up high in the room"), 220, "".join(b), \
        _t(L, "Fio comum dentro de casa, para ondas curtas: rente ao teto, de preferência passando por uma janela, e preso na telescópica.",
           "Plain wire indoors, for shortwave: along the ceiling, ideally past a window, and clipped to the telescopic antenna.")


# ---------------------------------------------------------------- dipolo de FM
def dipolo(L):
    b = [_cota(30, 30, 310, 30), _text(170, 20, _t(L, "1,46 m para 98 MHz", "1.46 m for 98 MHz"), "d-title"),
         _ant("M30,52 H160"), _ant("M180,52 H310"), '<rect class="a-conector" x="160" y="45" width="20" height="14" rx="2"/>',
         _text(95, 74, "73 cm", "d-num"), _text(245, 74, "73 cm", "d-num"),
         _line(170, 59, 170, 100), _text(180, 90, _t(L, "cabo coaxial", "coaxial cable"), "d-sub", "start"), _caixa(142, 100, 56, 30, _t(L, "rádio", "radio")),
         '<line class="a-regua" x1="4" y1="146" x2="336" y2="146"/>', _text(4, 164, _t(L, "visto de cima", "from above"), "d-lbl", "start"),
         _ant("M130,206 H210"), _line(170, 198, 170, 172, arrow=True), _line(170, 214, 170, 240, arrow=True),
         _text(182, 184, _t(L, "capta mais", "picks up most"), "d-sub", "start"), _text(182, 238, _t(L, "capta mais", "picks up most"), "d-sub", "start"),
         _text(118, 210, _t(L, "quase nada", "almost nothing"), "d-sub", "end"), _text(222, 210, _t(L, "quase nada", "almost nothing"), "d-sub", "start")]
    return _t(L, "Duas hastes de 73 cm em linha, com o cabo coaxial saindo do meio para o rádio. Visto de cima, o dipolo deitado capta mais de frente e de costas e quase nada pelas pontas.",
              "Two 73 cm rods in line, with the coaxial cable leaving the middle for the radio. From above, a horizontal dipole picks up most from the front and back and almost nothing from the tips."), \
        _t(L, "Dipolo de FM", "FM dipole"), 250, "".join(b), \
        _t(L, "Dipolo para o FM comum. Deitado, ele tem direção; em pé, capta de todos os lados.", "Dipole for ordinary FM. Horizontal, it is directional; vertical, it picks up from all sides.")


# ---------------------------------------------------------------- Yagi
def yagi(L):
    b = [_text(4, 16, _t(L, "vista de cima", "from above"), "d-lbl", "start"), _line(50, 100, 232, 100, "a-barra"),
         _ant("M50,34 V166", " a-fraca"), _ant("M120,40 V93"), _ant("M120,107 V160"), _ant("M178,48 V152", " a-fraca"), _ant("M230,52 V148", " a-fraca"),
         _line(246, 100, 330, 100, "d-acc", arrow=True), _text(334, 88, _t(L, "emissora", "station"), "d-title", "end"),
         _text(50, 186, _t(L, "refletor", "reflector"), "d-sub"), _text(120, 186, _t(L, "dipolo", "dipole"), "d-title"), _text(204, 186, _t(L, "diretores", "directors"), "d-sub"),
         _text(120, 204, _t(L, "(aqui liga o cabo)", "(the cable goes here)"), "d-sub")]
    return _t(L, "Vista de cima: quatro hastes paralelas numa barra. A maior, atrás, é o refletor; a seguinte é o dipolo, onde liga o cabo; as duas menores, na frente, são os diretores e apontam para a emissora.",
              "From above: four parallel rods on a boom. The longest, at the back, is the reflector; the next is the dipole, where the cable goes; the two shorter ones, in front, are the directors and point at the station."), \
        _t(L, "Yagi de FM", "FM Yagi"), 214, "".join(b), \
        _t(L, "Yagi: um dipolo com hastes que concentram a recepção para a frente. Quanto mais diretores, mais estreita a mira.", "Yagi: a dipole with rods that focus reception forward. The more directors, the narrower the aim.")


# ---------------------------------------------------------------- loop passivo
def loop_passivo(L):
    b = ['<circle class="a-ant" cx="78" cy="74" r="58"/>', _cota(24, 74, 132, 74), _text(78, 66, _t(L, "cerca de 60 cm", "about 60 cm"), "d-num"),
         '<rect class="a-conector" x="66" y="126" width="24" height="13" rx="2"/>', _line(78, 139, 78, 164), _text(88, 156, _t(L, "cabo", "cable"), "d-sub", "start"),
         _caixa(50, 164, 56, 30, _t(L, "rádio", "radio")),
         '<line class="a-regua" x1="156" y1="8" x2="156" y2="196"/>', _text(248, 18, _t(L, "visto de cima", "from above"), "d-lbl"),
         _ant("M216,100 H280"), _line(170, 100, 206, 100, "d-acc", arrow=True), _line(326, 100, 290, 100, "d-acc", arrow=True),
         _text(248, 124, _t(L, "beirada: capta mais", "edge: picks up most"), "d-title"),
         _path("M236,40 l6,-6 l4,12 l5,-14 l4,14 l6,-8", "d-line"), _line(248, 54, 248, 88, "d-dash"), _line(241, 66, 255, 78), _line(255, 66, 241, 78),
         _text(266, 74, _t(L, "ruído", "noise"), "d-sub", "start"), _text(248, 164, _t(L, "gire a face do aro", "turn the face of the loop"), "d-sub"), _text(248, 180, _t(L, "para a fonte de ruído", "toward the noise source"), "d-sub")]
    return _t(L, "À esquerda, um aro de cerca de 60 cm ligado por cabo ao rádio. À direita, visto de cima: ele capta mais pelas beiradas e quase nada pela face, que se vira para a fonte de ruído.",
              "On the left, a loop about 60 cm wide connected to the radio by cable. On the right, from above: it picks up most from the edges and almost nothing from the face, which is turned toward the noise source."), \
        _t(L, "Loop passivo", "Passive loop"), 204, "".join(b), \
        _t(L, "Loop passivo, para ondas médias e curtas. Girar o aro é metade do trabalho: ele anula o que vem de frente para a face.",
           "Passive loop, for medium wave and shortwave. Turning it is half the job: it cancels what comes straight at its face.")


def _parede(x, h):
    return _line(x, 28, x, 104, "a-parede") + _line(x, 150, x, h - 8, "a-parede") + _line(4, h - 8, 336, h - 8, "a-casa")


# ---------------------------------------------------------------- loop ativo
def loop_ativo(L):
    b = [_text(66, 16, _t(L, "fora", "outside"), "d-lbl"), _text(250, 16, _t(L, "dentro", "inside"), "d-lbl"), _parede(150, 212),
         '<circle class="a-ant" cx="66" cy="70" r="42"/>', '<rect class="d-acc-fill" x="54" y="108" width="24" height="16" rx="2"/>', _line(66, 124, 66, 204, "a-barra"),
         _path("M78,116 H100 V127 H172"), _text(66, 74, _t(L, "aro de aço", "steel loop"), "d-sub"), _text(82, 143, _t(L, "amplificador", "amplifier"), "d-sub", "start"),
         _caixa(172, 112, 66, 30, _t(L, "injetor", "injector")), _line(238, 127, 274, 127, arrow=True), _caixa(276, 112, 56, 30, _t(L, "rádio", "radio")),
         _line(205, 176, 205, 144, "d-acc", arrow=True), _text(205, 192, "USB, 5 V", "d-title"), _text(256, 98, _t(L, "só sinal", "signal only"), "d-sub"),
         _path("M160,96 C140,86 128,94 112,108", "d-acc", arrow=True), _text(162, 92, _t(L, "energia", "power"), "d-sub", "start")]
    return _t(L, "Fora de casa, o aro com o amplificador num mastro. O cabo entra pela janela até o injetor, que recebe 5 V do USB e manda energia para o aro; do injetor ao rádio passa só o sinal.",
              "Outside, the loop with its amplifier on a mast. The cable comes in through the window to the injector, which takes 5 V from USB and sends power up to the loop; only the signal goes from the injector to the radio."), \
        _t(L, "Loop ativo", "Active loop"), 212, "".join(b), \
        _t(L, "Loop ativo, como o MLA-30+. A ordem importa: aro, injetor, rádio. A saída do injetor marcada para o receptor é a única que vai ao rádio.",
           "Active loop, such as the MLA-30+. The order matters: loop, injector, radio. The injector output marked for the receiver is the only one that goes to the radio.")


# ---------------------------------------------------------------- mini-whip
def miniwhip(L):
    b = [_text(62, 16, _t(L, "fora", "outside"), "d-lbl"), _text(264, 16, _t(L, "dentro", "inside"), "d-lbl"), _parede(186, 212),
         '<rect class="d-acc-fill" x="38" y="32" width="16" height="36" rx="3"/>', _line(46, 68, 46, 204, "a-barra"),
         _path("M50,68 V127 H200"), _text(62, 48, _t(L, "no alto", "up high"), "d-title", "start"), _text(62, 64, _t(L, "caixa pequena", "small box"), "d-sub", "start"),
         _caixa(200, 112, 60, 30, _t(L, "injetor", "injector")), _line(260, 127, 278, 127, arrow=True), _caixa(280, 112, 54, 30, _t(L, "rádio", "radio")),
         _line(230, 176, 230, 144, "d-acc", arrow=True), _text(198, 192, _t(L, "bateria ou fonte", "battery or supply"), "d-title", "start"),
         _cota(52, 172, 180, 172), _text(116, 164, _t(L, "longe da casa", "far from the house"), "d-sub")]
    return _t(L, "Uma antena pequena, dentro de uma caixa, no alto de um mastro longe da casa. O cabo vai até o injetor, alimentado por bateria ou fonte, e dali ao rádio.",
              "A small antenna, inside a box, on top of a mast far from the house. The cable goes to the injector, fed by a battery or supply, and from there to the radio."), \
        _t(L, "Mini-whip", "Mini-whip"), 212, "".join(b), \
        _t(L, "Mini-whip, para ondas longas, médias e curtas baixas. É a altura e a distância da casa que fazem ela funcionar.",
           "Mini-whip, for longwave, medium wave and lower shortwave. Height and distance from the house are what make it work.")


# ---------------------------------------------------------------- conectores
def conexoes(L):
    def vista(x, pino, cls):
        return (f'<circle class="{cls}" cx="{x}" cy="60" r="28"/><circle class="a-casa" cx="{x}" cy="60" r="18"/>'
                + (f'<circle class="d-acc-fill" cx="{x}" cy="60" r="5"/>' if pino else f'<circle class="a-furo" cx="{x}" cy="60" r="5"/>'))
    b = [_text(58, 18, _t(L, "no rádio", "on the radio"), "d-title"), _text(170, 18, _t(L, "antena certa", "right antenna"), "d-title"), _text(282, 18, _t(L, "de roteador", "from a router"), "d-title"),
         vista(58, False, "a-rosca"), vista(170, True, "a-rosca"), vista(282, False, "a-rosca"),
         _text(58, 108, _t(L, "SMA fêmea", "SMA female"), "d-num"), _text(170, 108, _t(L, "SMA macho", "SMA male"), "d-num"), _text(282, 108, _t(L, "RP-SMA macho", "RP-SMA male"), "d-num"),
         _text(58, 125, _t(L, "furo no meio", "hole in the middle"), "d-sub"), _text(170, 125, _t(L, "pino no meio", "pin in the middle"), "d-sub"), _text(282, 125, _t(L, "furo no meio", "hole in the middle"), "d-sub"),
         _path("M160,146 l7,7 l13,-14", "a-ok"), _path("M275,139 l14,14 M289,139 l-14,14", "a-nao"),
         _text(282, 174, _t(L, "não faz contato", "no contact"), "d-num"), _text(170, 174, _t(L, "funciona", "works"), "d-num")]
    return _t(L, "Três conectores vistos de frente. No rádio, SMA fêmea, com um furo no meio. A antena certa é SMA macho, com um pino. A de roteador, RP-SMA macho, tem furo no lugar do pino: encaixa na rosca, mas não faz contato.",
              "Three connectors seen head-on. On the radio, SMA female, with a hole in the middle. The right antenna is SMA male, with a pin. A router’s, RP-SMA male, has a hole instead of the pin: it screws on but makes no contact."), \
        _t(L, "Conector da antena", "Antenna connector"), 184, "".join(b), \
        _t(L, "Olhe o meio do conector antes de comprar: a antena para o DP-666 precisa ter o pino.", "Look at the middle of the connector before buying: an antenna for the DP-666 must have the pin.")


DESENHOS = {"mapa": mapa, "medidas": medidas, "fio": fio, "dipolo": dipolo, "yagi": yagi, "loop_passivo": loop_passivo,
            "loop_ativo": loop_ativo, "miniwhip": miniwhip, "conexoes": conexoes}


def desenho(nome, lang):
    desc, titulo, h, corpo, legenda = DESENHOS[nome](lang)
    svg = _svg(W, h, (f"fig-ant-{nome.replace('_', '-')}", titulo), desc, corpo, cls="diagram ant")
    return figure(svg, legenda, wide=False).replace('class="figure"', 'class="figure figure-ant"', 1)
