"""Janela-base dos aplicativos (Toplevel) com posicionamento e controle de instância."""
import tkinter as tk

from interface.tema import BG_APP
from nucleo.idiomas import t


class JanelaApp(tk.Toplevel):
    def __init__(self, sistema, chave, titulo, largura, altura, bg=BG_APP):
        super().__init__(sistema.root)
        self.sistema = sistema
        self.chave = chave
        self.titulo_app = titulo
        self.title(t(titulo))
        self.configure(bg=bg)
        raiz = sistema.root
        n = len(sistema.janelas)
        x = raiz.winfo_rootx() + max(0, (raiz.winfo_width() - largura) // 2) + 28 * n
        y = raiz.winfo_rooty() + max(0, (raiz.winfo_height() - altura) // 2) + 24 * n
        self.geometry(f"{largura}x{altura}+{x}+{y}")
        self.protocol("WM_DELETE_WINDOW", self.fechar)

    def ao_mudar_idioma(self):
        """Refaz o conteúdo no novo idioma (cada aplicativo monta os widgets em _montar)."""
        self.title(t(self.titulo_app))
        for w in self.winfo_children():
            w.destroy()
        self._montar()

    def _montar(self):
        pass

    def fechar(self):
        if self.sistema.janelas.get(self.chave) is self:
            self.sistema.janelas.pop(self.chave)
        if self.winfo_exists():
            self.destroy()