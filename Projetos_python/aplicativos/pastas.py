"""Gerenciador de pastas gráfico. Navega no mesmo sistema de arquivos virtual do Terminal,
então o que você cria com mkdir/touch/echo aparece aqui (e vice-versa)."""
import re
import tkinter as tk

from interface import icones
from interface.janela import JanelaApp
from interface.tema import BG_APP, BG_CLARO, BG_PAINEL, TEXTO, TEXTO_SUAVE, Botao, fonte_mono, fonte_ui
from nucleo.idiomas import t

ATALHOS = [("Home", []), ("Downloads", ["Downloads"]), ("Arquivos", ["Arquivos"]), ("Documentos", ["Documentos"])]
CELULA_L, CELULA_A = 112, 122


class Pastas(JanelaApp):
    def __init__(self, sistema):
        super().__init__(sistema, "pastas", "Pastas", 900, 560)
        self.fs = sistema.arquivos
        self.caminho = ["~"]
        self.selecionado = None
        self._job = None
        self._montar()

    def _montar(self):
        lateral = tk.Frame(self, bg=BG_PAINEL, width=150)
        lateral.pack(side="left", fill="y")
        lateral.pack_propagate(False)
        tk.Label(lateral, text=t("Locais"), bg=BG_PAINEL, fg=TEXTO_SUAVE, font=fonte_ui(10, True)).pack(anchor="w", padx=14, pady=(14, 6))
        for nome, sub in ATALHOS:
            Botao(lateral, nome, lambda s=sub: self._ir_para(["~"] + s), bg=BG_PAINEL, anchor="w",
                  fonte=fonte_ui(11), pady=6).pack(fill="x", padx=6)

        info = tk.Frame(self, bg=BG_PAINEL, width=250)
        info.pack(side="right", fill="y")
        info.pack_propagate(False)
        tk.Label(info, text=t("Informações"), bg=BG_PAINEL, fg=TEXTO_SUAVE, font=fonte_ui(10, True)).pack(anchor="w", padx=14, pady=(14, 6))
        self.txt_info = tk.Text(info, bg=BG_PAINEL, fg=TEXTO, bd=0, highlightthickness=0, wrap="word",
                                font=fonte_ui(10), padx=14, state="disabled", cursor="arrow")
        self.txt_info.pack(fill="both", expand=True)
        self.txt_info.tag_configure("titulo", font=fonte_ui(13, True), foreground="white")
        self.txt_info.tag_configure("rotulo", foreground=TEXTO_SUAVE)
        self.txt_info.tag_configure("conteudo", font=fonte_mono(10), foreground="#d6ffd6")

        centro = tk.Frame(self, bg=BG_APP)
        centro.pack(side="left", fill="both", expand=True)
        barra = tk.Frame(centro, bg=BG_APP)
        barra.pack(fill="x", padx=10, pady=10)
        Botao(barra, t("↑ Voltar"), self._subir, bg=BG_CLARO, pady=4).pack(side="left")
        self.lbl_caminho = tk.Label(barra, bg=BG_APP, fg="white", font=fonte_mono(11))
        self.lbl_caminho.pack(side="left", padx=12)

        self.canvas = tk.Canvas(centro, bg=BG_APP, highlightthickness=0)
        sb = tk.Scrollbar(centro, command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self._agendar)
        self.canvas.bind("<Button-1>", self._clique_vazio)
        self.canvas.bind("<MouseWheel>", lambda e: self.canvas.yview_scroll(-1 if e.delta > 0 else 1, "units"))
        self.canvas.bind("<Button-4>", lambda e: self.canvas.yview_scroll(-1, "units"))
        self.canvas.bind("<Button-5>", lambda e: self.canvas.yview_scroll(1, "units"))
        self.bind("<FocusIn>", lambda e: self._agendar())   # reflete mudanças feitas no Terminal

    # --------------------------------------------------------------- dados
    def _diretorio(self):
        ref = self.fs.raiz
        for p in self.caminho:
            ref = ref[p]
        return ref

    def _itens(self):
        d = self._diretorio()
        visiveis = [(n, v) for n, v in d.items() if not n.startswith(".")]
        return sorted(visiveis, key=lambda kv: (not isinstance(kv[1], dict), kv[0].lower()))

    # ---------------------------------------------------------- navegação
    def _ir_para(self, caminho):
        self.caminho, self.selecionado = list(caminho), None
        self._render()

    def _subir(self):
        if len(self.caminho) > 1:
            self._ir_para(self.caminho[:-1])

    def _abrir(self, nome):
        if isinstance(self._diretorio().get(nome), dict):
            self.after_idle(self._ir_para, self.caminho + [nome])

    def _selecionar(self, nome):
        self.selecionado = nome
        self.after_idle(self._render)   # fora do evento: o clique "vazio" ainda precisa enxergar o item

    def _clique_vazio(self, _e):
        if not self.canvas.find_withtag("current"):
            self.selecionado = None
            self._render()

    # ------------------------------------------------------------- desenho
    def _agendar(self, _e=None):
        if self._job:
            self.after_cancel(self._job)
        self._job = self.after(40, self._render)

    def _render(self):
        c = self.canvas
        c.delete("all")
        self.lbl_caminho.configure(text="/".join(self.caminho))
        itens = self._itens()
        colunas = max(1, c.winfo_width() // CELULA_L)
        if not itens:
            c.create_text(c.winfo_width() / 2, 80, text=t("(pasta vazia)"), fill=TEXTO_SUAVE, font=fonte_ui(12))
        for i, (nome, valor) in enumerate(itens):
            cx = CELULA_L / 2 + (i % colunas) * CELULA_L
            cy = 52 + (i // colunas) * CELULA_A
            tag = f"it{i}"
            if nome == self.selecionado:
                c.create_rectangle(cx - 50, cy - 42, cx + 50, cy + 70, fill="#3a3a46", outline="#6a6a80")
            if isinstance(valor, dict):
                icones.pasta(c, cx, cy, 60, tag)
            else:
                icones.arquivo(c, cx, cy, 56, tag, nome.rsplit(".", 1)[1] if "." in nome else "")
            curto = nome if len(nome) <= 26 else nome[:23] + "..."
            c.create_text(cx, cy + 50, text=curto, fill="white", width=CELULA_L - 14, font=fonte_ui(9), justify="center", tags=tag)
            c.tag_bind(tag, "<Button-1>", lambda e, n=nome: self._selecionar(n))
            c.tag_bind(tag, "<Double-Button-1>", lambda e, n=nome: self._abrir(n))
        linhas = (len(itens) + colunas - 1) // colunas
        c.configure(scrollregion=(0, 0, c.winfo_width(), 60 + linhas * CELULA_A))
        self._mostrar_info()

    def _mostrar_info(self):
        txt = self.txt_info
        txt.configure(state="normal")
        txt.delete("1.0", "end")
        nome = self.selecionado
        valor = self._diretorio().get(nome) if nome else None
        if nome is None or valor is None:
            txt.insert("end", t("Selecione um item.\n\nDuplo clique abre pastas."), "rotulo")
        else:
            eh_pasta = isinstance(valor, dict)
            txt.insert("end", nome + "\n\n", "titulo")
            if eh_pasta:
                tamanho = t("{n} item(ns)", n=len(valor))
            else:
                m = re.search(r"-\s*([\d.,]+\s*[KMGT]?B)\]", valor)
                tamanho = m.group(1) if m else f"{len(valor.encode('utf-8'))} bytes"
            for rotulo, texto in (("Tipo", t("Pasta") if eh_pasta else t("Arquivo")), ("Tamanho", tamanho),
                                  ("Dono", t("Você")), ("Permissões", t("Leitura/Escrita")), ("Modificado", t("Agora"))):
                txt.insert("end", f"{t(rotulo)}: ", "rotulo")
                txt.insert("end", texto + "\n")
            if not eh_pasta:
                txt.insert("end", f"\n{t('Conteúdo')}\n", "rotulo")
                txt.insert("end", valor if valor else t("(arquivo vazio)"), "conteudo")
        txt.configure(state="disabled")

    def fechar(self):
        if self._job:
            self.after_cancel(self._job)
        super().fechar()