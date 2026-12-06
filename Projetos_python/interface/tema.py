"""Paleta, fontes e utilidades de desenho compartilhadas pela interface."""
import functools
import tkinter as tk
import tkinter.font as tkfont

BG_APP = "#1b1b1f"
BG_PAINEL = "#25252b"
BG_CLARO = "#33333c"
TEXTO = "#f2f2f2"
TEXTO_SUAVE = "#9a9aa5"
DESTAQUE = "#d4202a"
VERDE = "#2fa84f"


@functools.lru_cache(maxsize=None)
def _familia(preferidas, padrao):
    disponiveis = set(tkfont.families(tk._default_root))
    return next((f for f in preferidas if f in disponiveis), padrao)


def fonte_mono(tamanho=11, negrito=False):
    fam = _familia(("JetBrains Mono", "DejaVu Sans Mono", "Consolas", "Menlo", "Courier New"), "Courier")
    return (fam, tamanho, "bold" if negrito else "normal")


def fonte_ui(tamanho=11, negrito=False):
    fam = _familia(("Segoe UI", "Ubuntu", "Helvetica Neue", "DejaVu Sans", "Arial"), "Helvetica")
    return (fam, tamanho, "bold" if negrito else "normal")


def retangulo_arredondado(c, x1, y1, x2, y2, r=12, **kw):
    """Desenha um retângulo de cantos arredondados (polígono suavizado) no canvas."""
    r = max(0, min(r, (x2 - x1) / 2, (y2 - y1) / 2))
    pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
           x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    return c.create_polygon(pts, smooth=True, **kw)


def _rgb(hexa):
    hexa = hexa.lstrip("#")
    return tuple(int(hexa[i:i + 2], 16) for i in (0, 2, 4))


def cor_gradiente(stops, t):
    """Interpola entre paradas [(t, '#rrggbb'), ...] e devolve '#rrggbb'."""
    t = max(0.0, min(1.0, t))
    for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
        if t <= t1:
            k = 0 if t1 == t0 else (t - t0) / (t1 - t0)
            a, b = _rgb(c0), _rgb(c1)
            return "#%02x%02x%02x" % tuple(round(a[i] + (b[i] - a[i]) * k) for i in range(3))
    return stops[-1][1]


def gradiente_diagonal(c, w, h, stops, tag="fundo", passo=6):
    """Preenche o canvas com um degradê diagonal (canto sup. esquerdo -> inferior direito)."""
    total = w + h
    largura = passo * 0.75 * 1.6
    for s in range(-passo, total + passo, passo):
        cor = cor_gradiente(stops, s / total)
        c.create_line(s, 0, s - h, h, fill=cor, width=largura, tags=tag)


def tamanho_fonte(n):
    return max(6, int(round(n)))


def clarear(cor, k=0.18):
    return cor_gradiente([(0.0, cor), (1.0, "#ffffff")], k)


class Botao(tk.Label):
    """Botão feito com Label: as cores funcionam igual em Windows, Linux e macOS."""

    def __init__(self, master, texto, comando, bg=BG_CLARO, fg=TEXTO, fonte=None, **kw):
        kw.setdefault("padx", 14)
        kw.setdefault("pady", 8)
        super().__init__(master, text=texto, bg=bg, fg=fg, font=fonte or fonte_ui(11, True), cursor="hand2", **kw)
        self._bg, self._fg, self._cmd, self._ativo = bg, fg, comando, True
        self.bind("<Enter>", lambda e: self._ativo and self.configure(bg=clarear(self._bg)))
        self.bind("<Leave>", lambda e: self.configure(bg=self._bg))
        self.bind("<ButtonRelease-1>", lambda e: self._cmd() if self._ativo else None)

    def ativar(self, sim=True):
        self._ativo = sim
        self.configure(cursor="hand2" if sim else "", fg=self._fg if sim else "#777780")

    def pintar(self, bg):
        self._bg = bg
        self.configure(bg=bg)


class ZonasCanvas:
    """Hover e clique em áreas retangulares de um Canvas, decididos só pela posição do mouse.

    Evita os eventos Enter/Leave por item do Canvas: um realce desenhado por cima do ícone
    fazia o Tk alternar Enter/Leave sem parar (loop que congelava o programa).
    """

    def __init__(self, canvas):
        self.c = canvas
        self.zonas, self.atual = [], None
        canvas.bind("<Motion>", self._mover, add="+")
        canvas.bind("<Leave>", self._sair_do_canvas, add="+")
        canvas.bind("<ButtonRelease-1>", self._soltar, add="+")

    def limpar(self):
        """Chamar depois de canvas.delete('all') (os itens do realce deixaram de existir)."""
        self.zonas, self.atual = [], None
        self.c.configure(cursor="")

    def adicionar(self, x1, y1, x2, y2, acao, entrar=None, sair=None):
        self.zonas.append((x1, y1, x2, y2, acao, entrar, sair))

    def sob_mouse(self, e):
        for z in self.zonas:
            if z[0] <= e.x <= z[2] and z[1] <= e.y <= z[3]:
                return z
        return None

    def _trocar(self, nova):
        if nova is self.atual:
            return
        antiga, self.atual = self.atual, nova
        if antiga and antiga[6]:
            antiga[6]()
        if nova and nova[5]:
            nova[5]()
        self.c.configure(cursor="hand2" if nova else "")

    def _mover(self, e):
        self._trocar(self.sob_mouse(e))

    def _sair_do_canvas(self, _e):
        self._trocar(None)

    def _soltar(self, e):
        z = self.sob_mouse(e)
        if z and z[4]:
            z[4]()