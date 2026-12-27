import tkinter as tk

from interface import icones
from interface.tema import BG_APP, BG_CLARO, BG_PAINEL, Botao, fonte_ui
from jogos.adivinhacao import JogoAdivinhacao
from jogos.cara_ou_coroa import JogoCaraOuCoroa
from jogos.cobrinha import JogoCobrinha
from jogos.forca import JogoForca
from jogos.pergunta_resposta import JogoPerguntaResposta
from jogos.roleta_russa import JogoRoletaRussa
from nucleo.idiomas import t

JOGOS = [
    ("Jogo de adivinhação", JogoAdivinhacao, "#2f6fd1"),
    ("Cara ou Coroa", JogoCaraOuCoroa, "#b8860b"),
    ("Pergunta e resposta", JogoPerguntaResposta, "#7b3fc4"),
    ("Jogo da forca", JogoForca, "#1f7a39"),
    ("Roleta russa", JogoRoletaRussa, "#b3121b"),
    ("Jogo da cobrinha", JogoCobrinha, "#0f7c7c"),
]


class PlataformaJogos(tk.Frame):
    """Menu com os jogos. Cada jogo abre dentro desta mesma tela, com botão de voltar."""

    def __init__(self, master, sistema=None):
        super().__init__(master, bg=BG_APP)
        self.sistema = sistema
        self.menu()

    def _limpar(self):
        for w in self.winfo_children():
            w.destroy()

    def menu(self):
        self._limpar()
        topo = tk.Canvas(self, width=520, height=110, bg=BG_APP, highlightthickness=0)
        topo.pack(pady=(24, 4))
        icones.controle(topo, 260, 40, 76)
        topo.create_text(260, 92, text=t("Plataforma de Jogos"), fill="white", font=fonte_ui(20, True))

        grade = tk.Frame(self, bg=BG_APP)
        grade.pack(pady=14)
        for i, (nome, classe, cor) in enumerate(JOGOS):
            Botao(grade, t(nome), lambda c=classe: self.abrir(c), bg=cor, width=22, pady=12,
                  fonte=fonte_ui(12, True)).grid(row=i // 2, column=i % 2, padx=8, pady=8)

    def abrir(self, classe):
        self._limpar()
        barra = tk.Frame(self, bg=BG_PAINEL)
        barra.pack(fill="x")
        Botao(barra, t("◀ Voltar à plataforma de jogos"), self.menu, bg=BG_CLARO, pady=5,
              fonte=fonte_ui(10, True)).pack(side="left", padx=8, pady=6)
        jogo = classe(self)
        jogo.pack(fill="both", expand=True)