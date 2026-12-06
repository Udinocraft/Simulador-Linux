"""Janela-base dos aplicativos (Toplevel) com posicionamento e controle de instância."""
import tkinter as tk

from interface.tema import BG_APP


class JanelaApp(tk.Toplevel):
    def __init__(self, sistema, chave, titulo, largura, altura, bg=BG_APP):
        super().__init__(sistema.root)
        self.sistema = sistema
        self.chave = chave
        self.title(titulo)
        self.configure(bg=bg)
        raiz = sistema.root
        n = len(sistema.janelas)
        x = raiz.winfo_rootx() + max(0, (raiz.winfo_width() - largura) // 2) + 28 * n
        y = raiz.winfo_rooty() + max(0, (raiz.winfo_height() - altura) // 2) + 24 * n
        self.geometry(f"{largura}x{altura}+{x}+{y}")
        self.protocol("WM_DELETE_WINDOW", self.fechar)

    def fechar(self):
        if self.sistema.janelas.get(self.chave) is self:
            self.sistema.janelas.pop(self.chave)
        if self.winfo_exists():
            self.destroy()