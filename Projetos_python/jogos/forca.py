import random
import string
import tkinter as tk

from interface.tema import BG_APP, BG_CLARO, DESTAQUE, VERDE, Botao, fonte_mono, fonte_ui
from jogos.base import JogoBase
from nucleo import idiomas
from nucleo.idiomas import t

PALAVRAS = {
    "pt": ["python", "programacao", "computador", "teclado", "linux", "terminal"],
    "en": ["python", "programming", "computer", "keyboard", "linux", "terminal"],   # também usada em zh, ja e ru
    "de": ["python", "programmierung", "computer", "tastatur", "linux", "terminal"],
}
TENTATIVAS = 6


class JogoForca(JogoBase):
    TITULO = "Jogo da Forca"

    def __init__(self, master):
        super().__init__(master)
        corpo = tk.Frame(self, bg=BG_APP)
        corpo.pack()
        self.desenho = tk.Canvas(corpo, width=190, height=230, bg=BG_APP, highlightthickness=0)
        self.desenho.pack(side="left", padx=14)
        direita = tk.Frame(corpo, bg=BG_APP)
        direita.pack(side="left", padx=14)
        self.lbl_palavra = tk.Label(direita, bg=BG_APP, fg="white", font=fonte_mono(24, True))
        self.lbl_palavra.pack(pady=(10, 4))
        self.lbl_status = tk.Label(direita, bg=BG_APP, fg="#9a9aa5", font=fonte_ui(11))
        self.lbl_status.pack()
        self.lbl_msg = tk.Label(direita, bg=BG_APP, fg="white", font=fonte_ui(12, True), wraplength=300)
        self.lbl_msg.pack(pady=6)

        teclado = tk.Frame(self, bg=BG_APP)
        teclado.pack(pady=6)
        self.teclas = {}
        for i, letra in enumerate(string.ascii_lowercase):
            b = Botao(teclado, letra.upper(), lambda l=letra: self.tentar(l), bg=BG_CLARO, width=2, pady=4,
                      fonte=fonte_ui(11, True))
            b.grid(row=i // 9, column=i % 9, padx=3, pady=3)
            self.teclas[letra] = b
        Botao(self, t("Novo jogo"), self.novo, bg=DESTAQUE, pady=5).pack(pady=4)

        self.bind("<Key>", lambda e: e.char.isalpha() and self.tentar(e.char.lower()))
        self.bind("<Button-1>", lambda e: self.focus_set())
        self.novo()
        self.focus_set()

    def novo(self):
        self.palavra = random.choice(PALAVRAS.get(idiomas.atual()[:2], PALAVRAS["en"]))
        self.descobertas = ["_"] * len(self.palavra)
        self.restantes = TENTATIVAS
        self.tentadas = set()
        self.fim = False
        for b in self.teclas.values():
            b.pintar(BG_CLARO)
            b.ativar(True)
        self.lbl_msg.configure(text=t("Digite ou clique em uma letra"), fg="white")
        self._atualizar()

    def tentar(self, letra):
        if self.fim or letra not in self.teclas or letra in self.tentadas:
            return
        self.tentadas.add(letra)
        if letra in self.palavra:
            for i, l in enumerate(self.palavra):
                if l == letra:
                    self.descobertas[i] = letra
            self.teclas[letra].pintar("#1f7a39")
            self.lbl_msg.configure(text=t("Boa! A letra está na palavra."), fg=VERDE)
        else:
            self.restantes -= 1
            self.teclas[letra].pintar("#7a1a20")
            self.lbl_msg.configure(text=t("Letra incorreta!"), fg="#ff8a8a")
        self.teclas[letra].ativar(False)
        if "_" not in self.descobertas:
            self.fim = True
            self.lbl_msg.configure(text=t("Parabéns! Você acertou a palavra: {palavra}", palavra=self.palavra), fg=VERDE)
        elif self.restantes <= 0:
            self.fim = True
            self.lbl_msg.configure(text=t("Você perdeu! A palavra era: {palavra}", palavra=self.palavra), fg="#ff8a8a")
        self._atualizar()

    def _atualizar(self):
        self.lbl_palavra.configure(text=" ".join(self.descobertas))
        self.lbl_status.configure(text=t("Tentativas restantes: {n}", n=self.restantes))
        self._desenhar(TENTATIVAS - self.restantes)

    def _desenhar(self, erros):
        c = self.desenho
        c.delete("all")
        cor = "#cfcfd6"
        for linha in ((20, 215, 150, 215), (50, 215, 50, 25), (50, 25, 125, 25), (125, 25, 125, 50)):
            c.create_line(*linha, fill="#8a6a3a", width=5)
        partes = [
            lambda: c.create_oval(111, 50, 139, 78, outline=cor, width=3),
            lambda: c.create_line(125, 78, 125, 138, fill=cor, width=3),
            lambda: c.create_line(125, 92, 100, 118, fill=cor, width=3),
            lambda: c.create_line(125, 92, 150, 118, fill=cor, width=3),
            lambda: c.create_line(125, 138, 102, 178, fill=cor, width=3),
            lambda: c.create_line(125, 138, 148, 178, fill=cor, width=3),
        ]
        for parte in partes[:erros]:
            parte()