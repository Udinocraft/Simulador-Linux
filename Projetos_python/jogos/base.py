"""Base comum dos jogos gráficos."""
import tkinter as tk

from interface.tema import BG_APP, fonte_ui
from nucleo.idiomas import t


class JogoBase(tk.Frame):
    TITULO = ""

    def __init__(self, master):
        super().__init__(master, bg=BG_APP, padx=20, pady=12)
        if self.TITULO:
            tk.Label(self, text=t(self.TITULO), bg=BG_APP, fg="white", font=fonte_ui(20, True)).pack(pady=(0, 10))

    def rotulo(self, texto="", tam=12, cor="white", negrito=False, **kw):
        lbl = tk.Label(self, text=texto, bg=BG_APP, fg=cor, font=fonte_ui(tam, negrito), **kw)
        lbl.pack(pady=4)
        return lbl

    def depois(self, ms, funcao, *args):
        """after() seguro: ignora se a tela do jogo já foi fechada."""
        def executar():
            if self.winfo_exists():
                funcao(*args)
        self.after(ms, executar)