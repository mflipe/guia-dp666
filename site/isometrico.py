"""Peças para desenhar cenas em projeção isométrica, em SVG, com as cores do tema da página.

O eixo x desce para a direita, o y desce para a esquerda e o z sobe. Quem desenha põe as peças de trás para a frente,
na ordem em que devem se cobrir. Cada material tem três tons, um por face: 1 em cima, 2 à esquerda, 3 à direita
(ver "materiais" em ui/css/conteudo/ilustracoes.css). Medidas em qualquer unidade; `s` é quantos pontos vale cada uma."""
import math

C30, S30 = math.cos(math.pi / 6), 0.5


def n(v):
    """Número curto: uma casa, sem zero à toa."""
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


class Cena:
    def __init__(self, ox, oy, s):
        self.ox, self.oy, self.s, self.b = ox, oy, s, []

    # ---- projeção
    def p(self, x, y, z=0):
        return self.ox + (x - y) * C30 * self.s, self.oy + (x + y) * S30 * self.s - z * self.s

    def pts(self, pontos):
        return " ".join(f"{n(a)},{n(b)}" for a, b in (self.p(*q) for q in pontos))

    def add(self, *pecas):
        self.b += pecas
        return self

    def svg(self):
        return "".join(self.b)

    # ---- superfícies
    def face(self, pontos, cls):
        return self.add(f'<polygon class="{cls}" points="{self.pts(pontos)}"/>')

    def caixa(self, x, y, z, dx, dy, dz, m):
        """Um bloco com um canto em (x, y, z): as três faces que se veem."""
        X, Y, Z = x + dx, y + dy, z + dz
        self.face([(x, Y, z), (X, Y, z), (X, Y, Z), (x, Y, Z)], f"i-{m}2 i-b")
        self.face([(X, y, z), (X, Y, z), (X, Y, Z), (X, y, Z)], f"i-{m}3 i-b")
        return self.face([(x, y, Z), (X, y, Z), (X, Y, Z), (x, Y, Z)], f"i-{m}1 i-b")

    def linha(self, pontos, cls, extra=""):
        return self.add(f'<polyline class="{cls}" points="{self.pts(pontos)}"{extra}/>')

    # ---- círculos: num plano perpendicular a x, y ou z, viram elipses com o eixo menor na direção desse eixo
    def disco(self, x, y, z, r, eixo, cls, extra=""):
        a, b = self.p(x, y, z)
        g = {"z": 0, "x": -60, "y": 60}[eixo]
        gira = f' transform="rotate({g} {n(a)} {n(b)})"' if g else ""
        return self.add(f'<ellipse class="{cls}" cx="{n(a)}" cy="{n(b)}" rx="{n(1.2247 * r * self.s)}" ry="{n(.7071 * r * self.s)}"{gira}{extra}/>')

    def cilindro(self, x, y, z, r, h, m):
        """Um cilindro em pé."""
        a, b = self.p(x, y, z)
        c = self.p(x, y, z + h)[1]
        rx, ry = 1.2247 * r * self.s, .7071 * r * self.s
        lado = f"M{n(a - rx)},{n(c)} V{n(b)} A{n(rx)},{n(ry)} 0 0 0 {n(a + rx)},{n(b)} V{n(c)} A{n(rx)},{n(ry)} 0 0 1 {n(a - rx)},{n(c)} Z"
        meio = f"M{n(a - rx * .05)},{n(b + ry)} A{n(rx)},{n(ry)} 0 0 0 {n(a + rx)},{n(b)} V{n(c)} A{n(rx)},{n(ry)} 0 0 1 {n(a - rx * .05)},{n(c + ry)} Z"
        self.add(f'<path class="i-{m}2 i-b" d="{lado}"/><path class="i-{m}3" d="{meio}"/>')
        return self.disco(x, y, z + h, r, "z", f"i-{m}1 i-b")

    # ---- tubos e fios: contorno, corpo e brilho, para parecerem redondos
    def tubo(self, pontos, w, m, fechado=False):
        d = "M" + " L".join(f"{n(a)},{n(b)}" for a, b in (self.p(*q) for q in pontos)) + (" Z" if fechado else "")
        return self.add(tubo(d, w, m))

    def aro(self, x, y, z, r, eixo, w, m, de=0, ate=360):
        """Um aro (ou arco) em pé, no plano perpendicular ao eixo x ou y. O ângulo zero fica embaixo."""
        k = max(12, int(abs(ate - de) / 7.5))
        q = []
        for i in range(k + (0 if ate - de == 360 else 1)):
            t = math.radians(de + (ate - de) * i / k - 90)
            u, v = r * math.cos(t), r * math.sin(t)
            q.append((x + u, y, z + v) if eixo == "y" else (x, y + u, z + v))
        return self.tubo(q, w, m, ate - de == 360)

    def sombra(self, x, y, r, r2=None, z=0):
        a, b = self.p(x, y, z)
        return self.add(f'<ellipse class="i-sombra" cx="{n(a)}" cy="{n(b)}" rx="{n(1.2247 * r * self.s)}" ry="{n(.7071 * (r2 or r) * self.s)}"/>')


def tubo(d, w, m):
    """Um caminho com volume: `m` é "a" (antena, na cor de destaque), "m" (metal) ou "c" (cabo)."""
    return (f'<path class="i-t{m}0" style="stroke-width:{n(w + 1.4)}" d="{d}"/><path class="i-t{m}1" style="stroke-width:{n(w)}" d="{d}"/>'
            + (f'<path class="i-t{m}2" style="stroke-width:{n(w * .32)}" transform="translate({n(-w * .16)} {n(-w * .2)})" d="{d}"/>' if w >= 2 else ""))
