import math
import random
import tkinter as tk

from interface.tema import BG_APP, DESTAQUE, VERDE, Botao, fonte_ui
from jogos.base import JogoBase


class JogoCaraOuCoroa(JogoBase):
    TITULO = "Cara ou Coroa"

    def __init__(self, master):
        super().__init__(master)
        self.moeda = tk.Canvas(self, width=200, height=180, bg=BG_APP, highlightthickness=0)
        self.moeda.pack()
        self.lbl_resultado = self.rotulo("Escolha um lado!", 14, negrito=True)
        self.lbl_placar = self.rotulo("Acertos: 0 de 0", 11, "#9a9aa5")
        linha = tk.Frame(self, bg=BG_APP)
        linha.pack(pady=8)
        Botao(linha, "Cara", lambda: self.escolher(1), bg="#c99a1e", width=8).pack(side="left", padx=8)
        Botao(linha, "Coroa", lambda: self.escolher(2), bg="#7b8493", width=8).pack(side="left", padx=8)
        self.acertos = self.jogadas = 0
        self.girando = False
        self._moeda(1.0, "?", "#c99a1e")

    def _moeda(self, escala, texto, cor):
        c = self.moeda
        c.delete("all")
        rx = max(6, 70 * abs(escala))
        c.create_oval(100 - rx, 20, 100 + rx, 160, fill=cor, outline="#f3d27a", width=4)
        if abs(escala) > 0.35:
            c.create_text(100, 90, text=texto, fill="white", font=fonte_ui(max(8, int(26 * abs(escala))), True))

    def escolher(self, escolha):
        if self.girando:
            return
        self.girando, self.escolha = True, escolha
        self.resultado = random.randint(1, 2)
        self.lbl_resultado.configure(text="Girando...", fg="white")
        self._girar(0)

    def _girar(self, i):
        total = 18
        if i < total:
            face = (i // 3) % 2 == 0
            self._moeda(math.cos(i * math.pi / 3), "CARA" if face else "COROA", "#c99a1e" if face else "#7b8493")
            self.depois(55, self._girar, i + 1)
            return
        cara = self.resultado == 1
        self._moeda(1.0, "CARA" if cara else "COROA", "#c99a1e" if cara else "#7b8493")
        acertou = self.escolha == self.resultado
        self.jogadas += 1
        self.acertos += acertou
        self.lbl_resultado.configure(text=f"Resultado: {'Cara' if cara else 'Coroa'}!  "
                                          f"{'Você acertou!' if acertou else 'Você errou!'}",
                                     fg=VERDE if acertou else "#ff8a8a")
        self.lbl_placar.configure(text=f"Acertos: {self.acertos} de {self.jogadas}")
        self.girando = False