"""Configurações (aberta pela engrenagem da área de trabalho): escolha do idioma."""
import tkinter as tk

from interface.janela import JanelaApp
from interface.tema import BG_APP, BG_PAINEL, DESTAQUE, TEXTO_SUAVE, Botao, fonte_ui
from nucleo import idiomas
from nucleo.idiomas import t


class Configuracoes(JanelaApp):
    TITULO = "Configurações"

    def __init__(self, sistema):
        super().__init__(sistema, "configuracoes", self.TITULO, 580, 450)
        self._montar()

    def _montar(self):
        tk.Label(self, text=t("Idioma"), bg=BG_APP, fg="white", font=fonte_ui(20, True)).pack(pady=(18, 2))
        tk.Label(self, text=t("O idioma também define a moeda e o salário do banco."), bg=BG_APP, fg=TEXTO_SUAVE,
                 font=fonte_ui(10), wraplength=530).pack(pady=(0, 12))
        for codigo, i in idiomas.IDIOMAS.items():
            em_uso = codigo == idiomas.atual()
            marca = "●" if em_uso else "○"
            Botao(self, f"{marca}  {i.nome}   —   {t(i.moeda)} ({t(i.pais)})",
                  lambda c=codigo: self.after_idle(self.sistema.mudar_idioma, c),
                  bg=DESTAQUE if em_uso else BG_PAINEL, anchor="w", fonte=fonte_ui(11, em_uso), pady=9
                  ).pack(fill="x", padx=22, pady=3)
