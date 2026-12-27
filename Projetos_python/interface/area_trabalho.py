"""Área de trabalho: papel de parede vermelho/preto, relógio no topo e ícones à direita."""
import tkinter as tk

from aplicativos.relogio import CIDADES, preencher
from interface import icones
from interface.tema import Botao, ZonasCanvas, fonte_mono, fonte_ui, gradiente_diagonal, retangulo_arredondado
from nucleo.idiomas import t

PAPEL_DE_PAREDE = [(0.0, "#050505"), (0.45, "#3b070d"), (0.8, "#8f0f1b"), (1.0, "#d4202a")]
ICONES = [("Pastas", "pasta", "pastas"), ("Navegador", "navegador", "navegador"),
          ("Terminal", "terminal", "terminal"), ("Calendário", "calendario", "calendario")]


class AreaTrabalho(tk.Frame):
    def __init__(self, master, sistema):
        super().__init__(master, bg="#000000")
        self.sistema = sistema
        self.relogio = sistema.relogio
        self.canvas = tk.Canvas(self, highlightthickness=0, bd=0, bg="#000000")
        self.canvas.pack(fill="both", expand=True)
        self._painel = self._criar_painel()
        self._painel_visivel = False
        self._job = None
        self.canvas.bind("<Configure>", self._agendar_desenho)
        self.zonas = ZonasCanvas(self.canvas)
        self.canvas.bind("<ButtonRelease-1>", self._clique_fundo, add="+")
        self._tick()

    # ------------------------------------------------------------ desenho
    def _agendar_desenho(self, _e=None):
        if self._job:
            self.after_cancel(self._job)
        self._job = self.after(40, self._desenhar)

    def _desenhar(self):
        if not self.winfo_exists():
            return
        c = self.canvas
        w, h = c.winfo_width(), c.winfo_height()
        if w < 50 or h < 50:
            return
        c.delete("all")
        self.zonas.limpar()
        gradiente_diagonal(c, w, h, PAPEL_DE_PAREDE)

        # botão "Bloquear sessão" (canto superior esquerdo)
        forma = retangulo_arredondado(c, 16, 14, 176, 48, 14, fill="#1a0b0d", outline="#ffffff", width=1, tags="bloquear")
        c.create_text(96, 31, text=t("Bloquear sessão"), fill="white", font=fonte_ui(11, True), tags="bloquear")
        self.zonas.adicionar(16, 14, 176, 48, lambda: self.after(80, self.sistema.bloquear),
                             lambda: c.itemconfigure(forma, fill="#4a0f16"),
                             lambda: c.itemconfigure(forma, fill="#1a0b0d"))

        # engrenagem das configurações (canto superior direito)
        fundo = retangulo_arredondado(c, w - 58, 12, w - 16, 54, 14, fill="#1a0b0d", outline="#ffffff", width=1)
        icones.engrenagem(c, w - 37, 33, 28, "engrenagem")
        self.zonas.adicionar(w - 58, 12, w - 16, 54, lambda: self._abrir("configuracoes"),
                             lambda: c.itemconfigure(fundo, fill="#4a0f16"),
                             lambda: c.itemconfigure(fundo, fill="#1a0b0d"))

        # relógio centralizado no topo
        cx = w / 2
        c.create_text(cx + 2, 52, text="", fill="#000000", font=fonte_ui(44, True), tags=("relogio", "rel_sombra"))
        c.create_text(cx, 50, text="", fill="white", font=fonte_ui(44, True), tags=("relogio", "rel_hora"))
        c.create_text(cx, 92, text="", fill="#ffd9dc", font=fonte_ui(12), tags=("relogio", "rel_data"))
        self.zonas.adicionar(cx - 140, 20, cx + 140, 108, self._alternar_painel)
        self._atualizar_relogio()

        # ícones na coluna direita
        x = w - 82
        passo = max(92, min(120, (h - 150) / len(ICONES)))
        for i, (rotulo, desenho, app) in enumerate(ICONES):
            y = 110 + i * passo
            self._icone(i, x, y, t(rotulo), getattr(icones, desenho), app)

        self._janela_painel = c.create_window(cx, 112, window=self._painel, anchor="n",
                                              state="normal" if self._painel_visivel else "hidden")

    def _icone(self, i, x, y, rotulo, desenho, app):
        c = self.canvas
        tag = f"ic{i}"
        c.create_text(x + 1, y + 49, text=rotulo, fill="#000000", font=fonte_ui(11, True), tags=tag)
        c.create_text(x, y + 48, text=rotulo, fill="white", font=fonte_ui(11, True), tags=tag)
        desenho(c, x, y, 64, tag)
        # realce "disabled": o Tk nunca o considera alvo do mouse (não interfere no hover)
        destaque = retangulo_arredondado(c, x - 46, y - 40, x + 46, y + 62, 14, fill="", outline="#ffffff",
                                         width=2, state="hidden")
        self.zonas.adicionar(x - 46, y - 40, x + 46, y + 62, lambda: self._abrir(app),
                             lambda: c.itemconfigure(destaque, state="disabled"),
                             lambda: c.itemconfigure(destaque, state="hidden"))

    def _abrir(self, app):
        self._fechar_painel()
        # só depois que o mouse foi solto: criar janela com o botão ainda pressionado trava o ponteiro
        self.after(80, self.sistema.abrir_app, app)

    # ------------------------------------------------------------- relógio
    def _criar_painel(self):
        quadro = tk.Frame(self.canvas, bg="#1a0b0d", highlightbackground="white", highlightthickness=1, padx=10, pady=8)
        tk.Label(quadro, text=t("Mudar fuso horário"), bg="#1a0b0d", fg="#ffd9dc", font=fonte_ui(10, True)).pack(pady=(0, 6))
        self._botoes = []
        for i, (nome, _, _) in enumerate(CIDADES):
            b = Botao(quadro, "", lambda i=i: self._escolher(i), bg="#2a1114", fonte=fonte_mono(11),
                      anchor="w", width=27, pady=4)
            b.pack(fill="x", pady=1)
            self._botoes.append(b)
        self._atualizar_painel()
        return quadro

    def _atualizar_painel(self):
        for i, b in enumerate(self._botoes):
            marca = "● " if i == self.relogio.indice else "   "
            b.configure(text=f"{marca}{preencher(t(CIDADES[i][0]), 17)}{self.relogio.hora(i)[:5]}")

    def _escolher(self, i):
        self.relogio.escolher(i)
        self._atualizar_relogio()
        self._atualizar_painel()
        self._fechar_painel()

    def _alternar_painel(self):
        self._painel_visivel = not self._painel_visivel
        self.canvas.itemconfigure(self._janela_painel, state="normal" if self._painel_visivel else "hidden")

    def _fechar_painel(self):
        if self._painel_visivel:
            self._painel_visivel = False
            self.canvas.itemconfigure(self._janela_painel, state="hidden")

    def _clique_fundo(self, e):
        if self.zonas.sob_mouse(e) is None:
            self._fechar_painel()

    def _atualizar_relogio(self):
        hora = self.relogio.hora()
        self.canvas.itemconfigure("rel_hora", text=hora)
        self.canvas.itemconfigure("rel_sombra", text=hora)
        self.canvas.itemconfigure("rel_data", text=f"{t(self.relogio.cidade)}  •  {self.relogio.data_extenso()}")

    def _tick(self):
        if not self.winfo_exists():
            return
        self._atualizar_relogio()
        if self._painel_visivel:
            self._atualizar_painel()
        self.after(500, self._tick)