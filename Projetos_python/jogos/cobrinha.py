"""Jogo da cobrinha com loja de skins. As compras são descontadas da conta do banco."""
import random
import tkinter as tk
from collections import namedtuple

from interface.tema import BG_APP, BG_CLARO, BG_PAINEL, DESTAQUE, TEXTO_SUAVE, VERDE, Botao, fonte_ui
from jogos.base import JogoBase
from nucleo.idiomas import dinheiro, t

COLUNAS, LINHAS, CELULA = 22, 20, 20
VELOCIDADE_INICIAL, VELOCIDADE_MAXIMA = 140, 65     # ms por passo (menor = mais rápido)
DIRECOES = {"Up": (0, -1), "Down": (0, 1), "Left": (-1, 0), "Right": (1, 0),
            "w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0)}

# percentual = quanto a skin custa em % do salário mínimo do país (poder de compra)
Skin = namedtuple("Skin", "nome percentual cabeca corpo")
SKINS = {
    "classica": Skin("Clássica", 0, "#3ddc68", ("#2fa84f",)),
    "coral": Skin("Coral", 1, "#1c1c1c", ("#e0332c", "#e0332c", "#f5f0dc", "#1c1c1c", "#f5f0dc")),
    "neon": Skin("Neon", 2, "#ff2fd0", ("#00f0ff", "#ff2fd0")),
    "tigre": Skin("Tigre", 3, "#ff9a1f", ("#ff8a00", "#ff8a00", "#2a1a08")),
    "gelo": Skin("Gelo", 5, "#e8fbff", ("#bfefff", "#8fd8f5", "#5cb8e6")),
    "arco_iris": Skin("Arco-íris", 8, "#ff4b4b", ("#ff4b4b", "#ff9f1c", "#ffe34d", "#3ddc68", "#3b9dff", "#9b5cff")),
    "dourada": Skin("Dourada", 12, "#ffe27a", ("#ffcb2e", "#d99a0b")),
    "dragao": Skin("Dragão", 20, "#ff3b1f", ("#7a0c12", "#b3121b", "#ff6a00", "#ffcb2e")),
}


def desenhar_segmento(c, x, y, s, skin, indice, direcao=(1, 0)):
    """Desenha um segmento (0 = cabeça) com canto superior esquerdo em (x, y) e lado `s`."""
    if indice:
        c.create_oval(x + 1, y + 1, x + s - 1, y + s - 1, fill=skin.corpo[(indice - 1) % len(skin.corpo)],
                      outline="#111115", tags="cobra")
        return
    c.create_oval(x, y, x + s, y + s, fill=skin.cabeca, outline="white", tags="cobra")
    dx, dy = direcao
    for lado in (-1, 1):                              # olhos voltados para a direção do movimento
        ox = x + s / 2 + dx * s * 0.18 - dy * lado * s * 0.22
        oy = y + s / 2 + dy * s * 0.18 + dx * lado * s * 0.22
        for raio, cor in ((s * 0.14, "white"), (s * 0.07, "black")):
            c.create_oval(ox - raio, oy - raio, ox + raio, oy + raio, fill=cor, outline="", tags="cobra")


class JogoCobrinha(JogoBase):
    TITULO = "Jogo da Cobrinha"

    def __init__(self, master):
        super().__init__(master)
        self.sistema = master.sistema
        self._job = None

        corpo = tk.Frame(self, bg=BG_APP)
        corpo.pack()
        esquerda = tk.Frame(corpo, bg=BG_APP)
        esquerda.pack(side="left", anchor="n")
        self.lbl_pontos = tk.Label(esquerda, bg=BG_APP, fg="white", font=fonte_ui(11, True))
        self.lbl_pontos.pack(pady=(0, 4))
        self.tela = tk.Canvas(esquerda, width=COLUNAS * CELULA, height=LINHAS * CELULA, bg="#15151a",
                              highlightthickness=1, highlightbackground="#45454f")
        self.tela.pack()
        tk.Label(esquerda, text=t("Setas ou WASD movem  •  Espaço pausa"), bg=BG_APP, fg=TEXTO_SUAVE,
                 font=fonte_ui(9)).pack(pady=4)

        self.loja = tk.Frame(corpo, bg=BG_PAINEL, padx=10, pady=8)
        self.loja.pack(side="left", anchor="n", padx=(12, 0))

        self.bind("<Key>", self._tecla)
        self.bind("<Button-1>", lambda e: self.focus_set())
        self.tela.bind("<Button-1>", lambda e: self.focus_set())
        self._desenhar_loja()
        self.novo()
        self.focus_set()

    @property
    def skin(self):
        return SKINS[self.sistema.skin_cobra]

    # ----------------------------------------------------------------- jogo
    def novo(self):
        self._parar()
        x, y = COLUNAS // 2, LINHAS // 2
        self.cobra = [(x - i, y) for i in range(4)]
        self.direcao = (1, 0)
        self.fila = []                # curvas pedidas e ainda não executadas
        self.pontos = 0
        self.estado = "pronto"        # pronto | jogando | pausado | fim
        self.fim_texto = ""
        self._nova_comida()
        self._desenhar()

    def _nova_comida(self):
        livres = [(x, y) for x in range(COLUNAS) for y in range(LINHAS) if (x, y) not in self.cobra]
        self.comida = random.choice(livres) if livres else None

    def _parar(self):
        if self._job:
            self.after_cancel(self._job)
            self._job = None

    def _agendar(self):
        self._parar()
        self._job = self.after(max(VELOCIDADE_MAXIMA, VELOCIDADE_INICIAL - 3 * self.pontos), self._passo)

    def destroy(self):
        self._parar()
        super().destroy()

    def _tecla(self, e):
        k = e.keysym if len(e.keysym) > 1 else e.keysym.lower()
        if k in DIRECOES:
            self._virar(DIRECOES[k])
        elif k == "space":
            self.pausar()
        elif k in ("Return", "KP_Enter") and self.estado == "fim":
            self.novo()

    def _virar(self, nova):
        if self.estado not in ("pronto", "jogando"):
            return
        ultima = self.fila[-1] if self.fila else self.direcao
        oposta = (-ultima[0], -ultima[1])
        if nova not in (ultima, oposta) and len(self.fila) < 2:
            self.fila.append(nova)
        if self.estado == "pronto" and nova != oposta:
            self.estado = "jogando"
            self._desenhar()
            self._agendar()

    def pausar(self):
        if self.estado == "jogando":
            self._parar()
            self.estado = "pausado"
        elif self.estado == "pausado":
            self.estado = "jogando"
            self._agendar()
        self._desenhar()

    def _passo(self):
        self._job = None
        if self.fila:
            self.direcao = self.fila.pop(0)
        x, y = self.cobra[0][0] + self.direcao[0], self.cobra[0][1] + self.direcao[1]
        comeu = (x, y) == self.comida
        corpo = self.cobra if comeu else self.cobra[:-1]      # a cauda sai do lugar neste passo
        if not (0 <= x < COLUNAS and 0 <= y < LINHAS) or (x, y) in corpo:
            self._terminar("Fim de jogo")
            return
        self.cobra = [(x, y)] + corpo
        if comeu:
            self.pontos += 1
            self.sistema.recorde_cobra = max(self.sistema.recorde_cobra, self.pontos)
            self._nova_comida()
            if self.comida is None:
                self._terminar("Você venceu!")
                return
        self._desenhar()
        self._agendar()

    def _terminar(self, texto):
        self.estado, self.fim_texto = "fim", texto
        self._desenhar()

    # -------------------------------------------------------------- desenho
    def _desenhar(self):
        c, s = self.tela, CELULA
        c.delete("all")
        for x in range(COLUNAS):
            for y in range(x % 2, LINHAS, 2):
                c.create_rectangle(x * s, y * s, (x + 1) * s, (y + 1) * s, fill="#1a1a20", outline="")
        if self.comida:
            x, y = self.comida[0] * s, self.comida[1] * s
            c.create_oval(x + 3, y + 4, x + s - 3, y + s - 2, fill="#e8323c", outline="")
            c.create_line(x + s / 2, y + 5, x + s / 2 + 3, y, fill="#6fd08c", width=2)
        for i in range(len(self.cobra) - 1, -1, -1):
            px, py = self.cobra[i]
            desenhar_segmento(c, px * s, py * s, s, self.skin, i, self.direcao)
        self.lbl_pontos.configure(text=t("Pontos: {n}   •   Recorde: {recorde}", n=self.pontos,
                                         recorde=self.sistema.recorde_cobra))
        avisos = {"pronto": ("", t("Aperte uma seta para começar")),
                  "pausado": (t("Pausado"), t("Espaço para continuar")),
                  "fim": (t(self.fim_texto) if self.fim_texto else "", t("Enter para jogar de novo"))}
        if self.estado in avisos:
            titulo, dica = avisos[self.estado]
            cx, cy = COLUNAS * s / 2, 110
            c.create_rectangle(cx - 170, cy - 44, cx + 170, cy + 44, fill="#0c0c10", outline="#45454f")
            if titulo:
                c.create_text(cx, cy - 14, text=titulo, fill="white", font=fonte_ui(18, True))
            c.create_text(cx, cy + (20 if titulo else 0), text=dica, fill="#d0d0d8", font=fonte_ui(11), width=320,
                          justify="center")

    # ----------------------------------------------------------------- loja
    def _desenhar_loja(self, aviso="", cor=VERDE):
        for w in self.loja.winfo_children():
            w.destroy()
        tk.Label(self.loja, text=t("Loja de skins"), bg=BG_PAINEL, fg="white", font=fonte_ui(13, True)).pack(anchor="w")
        tk.Label(self.loja, text=t("Saldo no banco: {valor}", valor=dinheiro(self.sistema.banco.saldo)), bg=BG_PAINEL,
                 fg="#8fe3a0", font=fonte_ui(10, True)).pack(anchor="w", pady=(0, 4))
        for chave, skin in SKINS.items():
            self._linha_loja(chave, skin)
        tk.Label(self.loja, text=aviso, bg=BG_PAINEL, fg=cor, font=fonte_ui(9, True), wraplength=275, height=2).pack()

    def _linha_loja(self, chave, skin):
        linha = tk.Frame(self.loja, bg=BG_PAINEL)
        linha.pack(fill="x", pady=2)
        amostra = tk.Canvas(linha, width=84, height=22, bg="#15151a", highlightthickness=0)
        amostra.pack(side="left")
        for i in range(6, -1, -1):
            desenhar_segmento(amostra, 66 - i * 10.5, 4, 14, skin, i)
        possui = chave in self.sistema.skins_cobra
        preco = self.sistema.banco.preco_local(skin.percentual) if skin.percentual else 0

        if chave == self.sistema.skin_cobra:
            texto, cor = t("Em uso"), VERDE
        elif possui:
            texto, cor = t("Usar"), BG_CLARO
        else:
            texto, cor = dinheiro(preco), DESTAQUE
        Botao(linha, texto, lambda: self.after_idle(self._clicar_skin, chave), bg=cor, fonte=fonte_ui(9, True),
              width=11, padx=2, pady=4).pack(side="right")
        nomes = tk.Frame(linha, bg=BG_PAINEL)
        nomes.pack(side="left", padx=8)
        tk.Label(nomes, text=t(skin.nome), bg=BG_PAINEL, fg="white", font=fonte_ui(10, True), pady=0).pack(anchor="w")
        situacao = t("Grátis") if not preco else (t("Comprada") if possui else dinheiro(preco))
        tk.Label(nomes, text=situacao, bg=BG_PAINEL, fg=TEXTO_SUAVE, font=fonte_ui(8), pady=0).pack(anchor="w")

    def _clicar_skin(self, chave):
        """Compra (se ainda não possui) e passa a usar a skin. Pausa a partida em andamento."""
        s, skin = self.sistema, SKINS[chave]
        if self.estado == "jogando":
            self.pausar()
        aviso, cor = "", VERDE
        if chave not in s.skins_cobra:
            if not s.banco.debitar(s.banco.preco_local(skin.percentual), "Compra de skin: {item}", skin.nome):
                self._desenhar_loja(t("Saldo insuficiente no banco!"), "#ff8a8a")
                return
            s.skins_cobra.add(chave)
            aviso = t("Skin comprada: {item}!", item=t(skin.nome))
        s.skin_cobra = chave
        self._desenhar_loja(aviso, cor)
        self._desenhar()
        self.focus_set()
