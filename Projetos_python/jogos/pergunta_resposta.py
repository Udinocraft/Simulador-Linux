import random
import tkinter as tk

from interface.tema import BG_APP, BG_CLARO, DESTAQUE, VERDE, Botao, fonte_ui
from jogos.base import JogoBase
from nucleo.idiomas import t

PERGUNTAS = [
    {"pergunta": "Qual civilização antiga construiu as pirâmides de Gizé?", "opcoes": {"A": "Mesopotâmia", "B": "Egito", "C": "Grécia", "D": "Roma"}, "resposta": "B"},
    {"pergunta": "Quanto é a raiz quadrada de 144?", "opcoes": {"A": "10", "B": "11", "C": "12", "D": "14"}, "resposta": "C"},
    {"pergunta": "Qual é o símbolo químico do ouro?", "opcoes": {"A": "Ag", "B": "Au", "C": "Fe", "D": "Pb"}, "resposta": "B"},
    {"pergunta": "Qual é a unidade de medida de velocidade no SI?", "opcoes": {"A": "km/h", "B": "m/s", "C": "N", "D": "m/s²"}, "resposta": "B"},
    {"pergunta": "Qual é o maior oceano do mundo?", "opcoes": {"A": "Atlântico", "B": "Índico", "C": "Pacífico", "D": "Ártico"}, "resposta": "C"},
]


class JogoPerguntaResposta(JogoBase):
    TITULO = "Pergunta e Resposta"

    def __init__(self, master):
        super().__init__(master)
        self.lbl_progresso = self.rotulo("", 11, "#9a9aa5")
        self.lbl_pergunta = self.rotulo("", 15, negrito=True, wraplength=460)
        self.area = tk.Frame(self, bg=BG_APP)
        self.area.pack(pady=8)
        self.lbl_feedback = self.rotulo("", 12, negrito=True)
        self.btn_proxima = Botao(self, t("Próxima"), self._proxima, bg=DESTAQUE)
        self.novo()

    def novo(self):
        self.perguntas = random.sample(PERGUNTAS, len(PERGUNTAS))
        self.indice = self.acertos = 0
        self._mostrar()

    def _mostrar(self):
        for w in self.area.winfo_children():
            w.destroy()
        self.btn_proxima.pack_forget()
        self.respondida = False
        self.lbl_feedback.configure(text="")
        item = self.perguntas[self.indice]
        self.lbl_progresso.configure(text=t("Pergunta {n} de {total}", n=self.indice + 1, total=len(self.perguntas)))
        self.lbl_pergunta.configure(text=t(item["pergunta"]))
        self.botoes = {}
        for letra in "ABCD":
            b = Botao(self.area, f"{letra})  {t(item['opcoes'][letra])}", lambda l=letra: self._responder(l),
                      bg=BG_CLARO, anchor="w", width=34, fonte=fonte_ui(12))
            b.pack(pady=3)
            self.botoes[letra] = b

    def _responder(self, letra):
        if self.respondida:
            return
        self.respondida = True
        certa = self.perguntas[self.indice]["resposta"]
        self.botoes[certa].pintar(VERDE)
        if letra == certa:
            self.acertos += 1
            self.lbl_feedback.configure(text=t("Correto!"), fg=VERDE)
        else:
            self.botoes[letra].pintar("#b3121b")
            self.lbl_feedback.configure(text=t("Errado! A resposta certa era: {certa}", certa=certa), fg="#ff8a8a")
        ultima = self.indice == len(self.perguntas) - 1
        self.btn_proxima.configure(text=t("Ver resultado") if ultima else t("Próxima"))
        self.btn_proxima.pack(pady=6)

    def _proxima(self):
        if self.indice + 1 < len(self.perguntas):
            self.indice += 1
            self._mostrar()
            return
        for w in self.area.winfo_children():
            w.destroy()
        self.btn_proxima.pack_forget()
        self.lbl_progresso.configure(text=t("Fim de jogo"))
        self.lbl_pergunta.configure(text=t("Você acertou {n} de {total} perguntas.", n=self.acertos, total=len(self.perguntas)))
        self.lbl_feedback.configure(text="")
        Botao(self.area, t("Jogar novamente"), self.novo, bg=DESTAQUE).pack()