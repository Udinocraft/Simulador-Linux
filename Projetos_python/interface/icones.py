"""Ícones desenhados com primitivas do Canvas (sem imagens externas).

Todas as funções têm a assinatura  icone(canvas, cx, cy, s=64, tag="")  e desenham o
ícone centrado em (cx, cy) com lado aproximado `s`.
"""
import math

from interface.tema import retangulo_arredondado as rr, tamanho_fonte, fonte_mono, fonte_ui


def pasta(c, cx, cy, s=64, tag=""):
    u = s / 64
    x1, y1, x2, y2 = cx - 30 * u, cy - 20 * u, cx + 30 * u, cy + 24 * u
    rr(c, x1, y1 - 9 * u, cx + 2 * u, y1 + 12 * u, 4 * u, fill="#d99a0b", outline="", tags=tag)
    rr(c, x1, y1, x2, y2, 6 * u, fill="#e8a912", outline="", tags=tag)
    rr(c, x1, y1 + 9 * u, x2, y2, 6 * u, fill="#ffcb2e", outline="#b8820a", width=max(1, 1.5 * u), tags=tag)


def navegador(c, cx, cy, s=64, tag=""):
    u = s / 64
    c.create_oval(cx - 30 * u, cy - 30 * u, cx + 30 * u, cy + 30 * u, fill="white", outline="", tags=tag)
    c.create_oval(cx - 24 * u, cy - 24 * u, cx + 24 * u, cy + 24 * u, fill="#1769e0", outline="", tags=tag)
    c.create_text(cx, cy, text="N", fill="white", font=fonte_ui(tamanho_fonte(28 * u), True), tags=tag)


def terminal(c, cx, cy, s=64, tag=""):
    u = s / 64
    c.create_rectangle(cx - 28 * u, cy - 28 * u, cx + 28 * u, cy + 28 * u,
                       fill="#000000", outline="white", width=max(2, 3 * u), tags=tag)
    c.create_text(cx, cy - 1 * u, text=">", fill="white", font=fonte_mono(tamanho_fonte(30 * u), True), tags=tag)


def calendario(c, cx, cy, s=64, tag=""):
    u = s / 64
    x1, y1, x2, y2 = cx - 25 * u, cy - 21 * u, cx + 25 * u, cy + 27 * u
    # folhas de papel aparecendo levemente atrás (levemente inclinadas)
    c.create_polygon(x1 + 3 * u, y1 - 3 * u, x2 + 5 * u, y1 - 7 * u, x2 + 5 * u, y2 - 5 * u, x1 + 3 * u, y2 - 1 * u,
                     fill="#f1f1f1", outline="#b9b9b9", tags=tag)
    c.create_polygon(x1 - 5 * u, y1 - 6 * u, x2 - 3 * u, y1 - 1 * u, x2 - 3 * u, y2 - 1 * u, x1 - 5 * u, y2 - 6 * u,
                     fill="#dcdcdc", outline="#a8a8a8", tags=tag)
    # calendário verde
    rr(c, x1, y1, x2, y2, 5 * u, fill="#2fa84f", outline="#1c7a37", width=max(1, 1.5 * u), tags=tag)
    rr(c, x1, y1, x2, y1 + 13 * u, 5 * u, fill="#1f7a39", outline="", tags=tag)
    for dx in (-13, 13):
        rr(c, cx + (dx - 2.5) * u, y1 - 5 * u, cx + (dx + 2.5) * u, y1 + 6 * u, 2 * u, fill="white", outline="#999", tags=tag)
    for i in range(3):
        for j in range(3):
            gx, gy = x1 + (6 + i * 14) * u, y1 + (19 + j * 9.5) * u
            c.create_rectangle(gx, gy, gx + 9 * u, gy + 6 * u, fill="white" if (i, j) != (1, 1) else "#ffe066",
                               outline="", tags=tag)


def calculadora(c, cx, cy, s=64, tag=""):
    u = s / 64
    x1, y1, x2, y2 = cx - 28 * u, cy - 28 * u, cx + 28 * u, cy + 28 * u
    rr(c, x1, y1, x2, y2, 5 * u, fill="#2b2f3a", outline="", tags=tag)
    lw = max(2, 2 * u)
    c.create_rectangle(x1, y1, x2, y2, outline="white", width=lw, tags=tag)
    c.create_line(cx, y1, cx, y2, fill="white", width=lw, tags=tag)
    c.create_line(x1, cy, x2, cy, fill="white", width=lw, tags=tag)
    fonte = fonte_ui(tamanho_fonte(22 * u), True)
    for sx, sy, simbolo in ((-14, -14, "+"), (14, -14, "×"), (-14, 14, "÷"), (14, 14, "−")):
        c.create_text(cx + sx * u, cy + sy * u, text=simbolo, fill="white", font=fonte, tags=tag)


def controle(c, cx, cy, s=64, tag=""):
    u = s / 64
    corpo = "#5a5f70"
    c.create_oval(cx - 34 * u, cy - 4 * u, cx - 10 * u, cy + 24 * u, fill=corpo, outline="", tags=tag)
    c.create_oval(cx + 10 * u, cy - 4 * u, cx + 34 * u, cy + 24 * u, fill=corpo, outline="", tags=tag)
    rr(c, cx - 31 * u, cy - 17 * u, cx + 31 * u, cy + 10 * u, 11 * u, fill=corpo, outline="", tags=tag)
    # direcional
    c.create_rectangle(cx - 19.5 * u, cy - 11 * u, cx - 16.5 * u, cy + 1 * u, fill="#f2f2f2", outline="", tags=tag)
    c.create_rectangle(cx - 24 * u, cy - 7 * u, cx - 12 * u, cy - 3 * u, fill="#f2f2f2", outline="", tags=tag)
    # botões coloridos
    for dx, dy, cor in ((0, -9, "#facc15"), (0, 1, "#22c55e"), (-5, -4, "#3b82f6"), (5, -4, "#ef4444")):
        c.create_oval(cx + (19 + dx - 3.2) * u, cy + (dy - 3.2) * u, cx + (19 + dx + 3.2) * u, cy + (dy + 3.2) * u,
                      fill=cor, outline="", tags=tag)
    # analógicos / botões centrais
    for dx in (-7, 7):
        c.create_oval(cx + (dx - 3.5) * u, cy + (8 - 3.5) * u, cx + (dx + 3.5) * u, cy + (8 + 3.5) * u,
                      fill="#2c2e36", outline="", tags=tag)


def banco(c, cx, cy, s=64, tag=""):
    u = s / 64
    pedra, sombra = "#f1ead6", "#b9ad8c"
    c.create_polygon(cx - 29 * u, cy - 9 * u, cx, cy - 28 * u, cx + 29 * u, cy - 9 * u, fill=pedra, outline=sombra, tags=tag)
    c.create_oval(cx - 4 * u, cy - 20 * u, cx + 4 * u, cy - 12 * u, fill="#2fa84f", outline="", tags=tag)
    for dx in (-20, -7, 7, 20):
        c.create_rectangle(cx + (dx - 3.5) * u, cy - 6 * u, cx + (dx + 3.5) * u, cy + 16 * u, fill=pedra, outline=sombra, tags=tag)
    c.create_rectangle(cx - 27 * u, cy + 16 * u, cx + 27 * u, cy + 21 * u, fill=pedra, outline=sombra, tags=tag)
    c.create_rectangle(cx - 31 * u, cy + 21 * u, cx + 31 * u, cy + 27 * u, fill=pedra, outline=sombra, tags=tag)


def engrenagem(c, cx, cy, s=64, tag="", cor="white", furo="#1a0b0d"):
    pontos, dentes = [], 8
    for i in range(dentes):
        base = 2 * math.pi * i / dentes
        for delta, raio in ((-0.27, 0.36), (-0.17, 0.5), (0.17, 0.5), (0.27, 0.36)):
            pontos += [cx + math.cos(base + delta) * raio * s, cy + math.sin(base + delta) * raio * s]
    c.create_polygon(pontos, fill=cor, outline="", tags=tag)
    c.create_oval(cx - 0.16 * s, cy - 0.16 * s, cx + 0.16 * s, cy + 0.16 * s, fill=furo, outline="", tags=tag)


def arquivo(c, cx, cy, s=64, tag="", rotulo=""):
    u = s / 64
    x1, y1, x2, y2 = cx - 20 * u, cy - 27 * u, cx + 20 * u, cy + 27 * u
    dobra = 12 * u
    c.create_polygon(x1, y1, x2 - dobra, y1, x2, y1 + dobra, x2, y2, x1, y2,
                     fill="#f4f4f4", outline="#9a9aa5", width=max(1, 1.5 * u), tags=tag)
    c.create_polygon(x2 - dobra, y1, x2 - dobra, y1 + dobra, x2, y1 + dobra, fill="#d0d0d6", outline="#9a9aa5", tags=tag)
    if rotulo:
        c.create_text(cx, cy + 8 * u, text=rotulo[:4].upper(), fill="#555", font=fonte_ui(tamanho_fonte(10 * u), True), tags=tag)
    else:
        for k in range(4):
            yy = cy - 4 * u + k * 7 * u
            c.create_line(x1 + 7 * u, yy, x2 - 7 * u, yy, fill="#b5b5bd", width=max(1, u), tags=tag)