import random
import tkinter as tk

from interface.tema import BG_CLARO, DESTAQUE, VERDE, Botao, fonte_ui
from jogos.base import JogoBase
from nucleo.idiomas import t


class JogoAdivinhacao(JogoBase):
    TITULO = "Jogo de Adivinhação"

    def __init__(self, master):
        super().__init__(master)
        self.dica = self.rotulo("", 13, wraplength=420)
        self.lbl_tentativas = self.rotulo("", 11, "#9a9aa5")
        self.entrada = tk.Entry(self, font=fonte_ui(18), justify="center", width=8, bd=0, bg="white", fg="#222",
                                insertbackground="#222", highlightthickness=0)
        self.entrada.pack(pady=10, ipady=6)
        self.entrada.bind("<Return>", lambda e: self.chutar())
        Botao(self, t("Chutar"), self.chutar, bg=DESTAQUE).pack(pady=4)
        Botao(self, t("Novo jogo"), self.novo, bg=BG_CLARO).pack(pady=4)
        self.novo()

    def novo(self):
        self.segredo = random.randint(1, 100)
        self.tentativas = 0
        self.dica.configure(text=t("Adivinhe o número entre 1 e 100"), fg="white")
        self.lbl_tentativas.configure(text=t("Tentativas: {n}", n=0))
        self.entrada.configure(state="normal")
        self.entrada.delete(0, "end")
        self.entrada.focus_set()

    def chutar(self):
        if str(self.entrada["state"]) == "disabled":
            return
        try:
            chute = int(self.entrada.get())
        except ValueError:
            self.dica.configure(text=t("Entrada inválida! Digite apenas números."), fg="#ff8a8a")
            return
        self.tentativas += 1
        self.lbl_tentativas.configure(text=t("Tentativas: {n}", n=self.tentativas))
        self.entrada.delete(0, "end")
        if chute < self.segredo:
            self.dica.configure(text=t("Muito baixo! Tente novamente."), fg="#ffd479")
        elif chute > self.segredo:
            self.dica.configure(text=t("Muito alto! Tente novamente."), fg="#ffd479")
        else:
            self.dica.configure(text=t("Parabéns! Você acertou em {n} tentativas.", n=self.tentativas), fg=VERDE)
            self.entrada.configure(state="disabled")