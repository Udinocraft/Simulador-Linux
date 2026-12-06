"""Navegador gráfico. Páginas internas: início, calculadora e plataforma de jogos."""
import tkinter as tk

from aplicativos.calculadora import Calculadora
from interface import icones
from interface.janela import JanelaApp
from interface.tema import BG_APP, BG_CLARO, BG_PAINEL, Botao, ZonasCanvas, fonte_mono, fonte_ui
from jogos.plataforma import PlataformaJogos

CONTEUDO_BG = "#2b2b31"


class Navegador(JanelaApp):
    def __init__(self, sistema, pagina="home"):
        super().__init__(sistema, "navegador", "Navegador", 820, 640)
        barra = tk.Frame(self, bg=BG_PAINEL, pady=8, padx=10)
        barra.pack(fill="x")
        Botao(barra, "◀", lambda: self.ir("home"), bg=BG_CLARO, fonte=fonte_ui(12, True), padx=12, pady=3).pack(side="left")
        self.endereco = tk.Label(barra, bg=BG_APP, fg="#d0d0d8", anchor="w", padx=12, pady=5, font=fonte_mono(11))
        self.endereco.pack(side="left", fill="x", expand=True, padx=(10, 0))
        self.conteudo = tk.Frame(self, bg=CONTEUDO_BG)
        self.conteudo.pack(fill="both", expand=True)
        self.ir(pagina)

    def ir(self, pagina):
        for w in self.conteudo.winfo_children():
            w.destroy()
        self.pagina = pagina
        self.endereco.configure(text=f"navegador://{pagina}")
        if pagina == "calculadora":
            tk.Frame(self.conteudo, bg=CONTEUDO_BG).pack(expand=True)
            Calculadora(self.conteudo).pack()
            tk.Frame(self.conteudo, bg=CONTEUDO_BG).pack(expand=True)
        elif pagina == "jogos":
            PlataformaJogos(self.conteudo, self.sistema).pack(fill="both", expand=True)
        else:
            self.pagina = "home"
            self.endereco.configure(text="navegador://home")
            self._home()

    def _home(self):
        c = tk.Canvas(self.conteudo, bg=CONTEUDO_BG, highlightthickness=0)
        c.pack(fill="both", expand=True)
        zonas = ZonasCanvas(c)
        c.bind("<Configure>", lambda e: self._desenhar_home(c, zonas))

    def _desenhar_home(self, c, zonas):
        c.delete("all")
        zonas.limpar()
        w = c.winfo_width()
        c.create_text(w / 2, 70, text="Bem-vindo ao Navegador", fill="white", font=fonte_ui(24, True))
        c.create_text(w / 2, 108, text="Escolha uma página", fill="#9a9aa5", font=fonte_ui(12))
        for i, (rotulo, desenho, pagina) in enumerate((("Calculadora", icones.calculadora, "calculadora"),
                                                       ("Plataforma de jogos", icones.controle, "jogos"))):
            x, y, tag = w / 2 + (-130 if i == 0 else 130), 230, f"pg{i}"
            fundo = c.create_oval(x - 62, y - 62, x + 62, y + 62, fill="#35353d", outline="", tags=tag)
            desenho(c, x, y, 84, tag)
            c.create_text(x, y + 92, text=rotulo, fill="white", font=fonte_ui(12, True), tags=tag)
            zonas.adicionar(x - 70, y - 66, x + 70, y + 110, lambda p=pagina: self.ir(p),
                            lambda f=fundo: c.itemconfigure(f, fill="#454550"),
                            lambda f=fundo: c.itemconfigure(f, fill="#35353d"))