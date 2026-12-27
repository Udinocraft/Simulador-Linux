"""Terminal gráfico (Tkinter): emula um terminal dentro de um widget Text.

- Os comandos rodam numa thread de trabalho (nmap/ping não travam a janela).
- A saída passa por um interpretador de cores ANSI.
- CTRL+C interrompe o comando em execução, CTRL+L limpa, TAB completa, setas navegam no histórico.
"""
import contextlib
import io
import os
import queue
import re
import threading
import tkinter as tk

from aplicativos.comandos import InterpretadorComandos
from interface.janela import JanelaApp
from interface.tema import fonte_mono
from nucleo import pynmap
from nucleo.idiomas import t

ANSI = re.compile(r"\x1b\[([0-9;]*)([A-Za-z])")
LIMPAR = "\x1b[H\x1b[J"
CORES_ANSI = {
    "30": "#555555", "31": "#e0554f", "32": "#4ade80", "33": "#e5c07b", "34": "#6aa0ff",
    "35": "#d58bf0", "36": "#56d4e0", "37": "#e6e6e6",
    "90": "#8a8f98", "91": "#ff6b6b", "92": "#5af78e", "93": "#f3f99d", "94": "#7aa7ff",
    "95": "#ff92df", "96": "#9aedfe", "97": "#ffffff", "2": "#8a8f98",
}
MODIFICADORES = {"Shift_L", "Shift_R", "Control_L", "Control_R", "Alt_L", "Alt_R", "Caps_Lock",
                 "Meta_L", "Meta_R", "Super_L", "Super_R", "Prior", "Next"}
MAX_LINHAS = 4000


class _Saida:
    """Substitui sys.stdout durante um comando: manda o texto para a janela, na ordem."""

    def __init__(self, destino):
        self.destino = destino

    def write(self, texto):
        if texto:
            self.destino(texto)
        return len(texto)

    def flush(self):
        pass

    def isatty(self):
        return False


class Terminal(JanelaApp):
    def __init__(self, sistema):
        super().__init__(sistema, "terminal", "Terminal", 940, 600, bg="#0c0c0c")
        self._fechado = False
        self.fila_entrada = queue.Queue()
        self.ocupado = False      # um comando está em execução
        self.lendo = False        # a digitação está liberada (prompt ou pergunta)
        self.pergunta = False     # a leitura atual vem de perguntar() (passwd, sudo)
        self.hist_nav, self.pos_nav = [], 0
        self._cor, self._negrito = None, False
        self.interp = InterpretadorComandos(sistema, self)
        self._montar()

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.interp.banner()
        self._escrever(buf.getvalue())
        self._novo_prompt()

    # -------------------------------------------------------------- widgets
    def _montar(self):
        self.texto = tk.Text(self, bg="#0c0c0c", fg="#e6e6e6", insertbackground="#e6e6e6",
                             font=fonte_mono(11), wrap="char", bd=0, highlightthickness=0,
                             padx=10, pady=8, undo=False, cursor="xterm", selectbackground="#264f78")
        barra = tk.Scrollbar(self, command=self.texto.yview, bg="#1b1b1b", troughcolor="#0c0c0c", bd=0)
        self.texto.configure(yscrollcommand=barra.set)
        barra.pack(side="right", fill="y")
        self.texto.pack(side="left", fill="both", expand=True)
        self.texto.tag_configure("negrito", font=fonte_mono(11, True))
        for codigo, cor in CORES_ANSI.items():
            self.texto.tag_configure("c" + codigo, foreground=cor)
        self.texto.bind("<Key>", self._tecla)
        self.texto.bind("<<Paste>>", self._colar)
        self.texto.bind("<Button-1>", lambda e: self.texto.focus_set())
        self.texto.focus_set()

    # ------------------------------------------------- saída (thread da UI)
    def _escrever(self, texto):
        if self._fechado:
            return
        texto = texto.replace("\r\n", "\n")
        for i, trecho in enumerate(texto.split(LIMPAR)):
            if i > 0:
                self.texto.delete("1.0", "end")
            self._escrever_ansi(trecho)
        self.texto.see("end")

    def _escrever_ansi(self, texto):
        pos = 0
        for m in ANSI.finditer(texto):
            self._inserir(texto[pos:m.start()])
            if m.group(2) == "m":
                self._sgr(m.group(1))
            pos = m.end()
        self._inserir(texto[pos:])

    def _sgr(self, parametros):
        for codigo in (parametros or "0").split(";"):
            codigo = codigo or "0"
            if codigo == "0":
                self._cor, self._negrito = None, False
            elif codigo == "1":
                self._negrito = True
            elif codigo in CORES_ANSI:
                self._cor = codigo

    def _inserir(self, trecho):
        trecho = trecho.replace("\r", "")
        if not trecho:
            return
        tags = []
        if self._cor:
            tags.append("c" + self._cor)
        if self._negrito:
            tags.append("negrito")
        self.texto.insert("end", trecho, tuple(tags))
        if int(self.texto.index("end-1c").split(".")[0]) > MAX_LINHAS:
            self.texto.delete("1.0", f"{MAX_LINHAS // 4}.0")

    def _marcar_entrada(self):
        t = self.texto
        t.mark_set("entrada", "end-1c")
        t.mark_gravity("entrada", "left")
        t.mark_set("insert", "end-1c")
        t.see("end")

    def _novo_prompt(self):
        if self._fechado:
            return
        self._cor, self._negrito = None, False
        self._escrever(self.interp.prompt())
        self._cor, self._negrito = None, False
        self._marcar_entrada()
        self.ocupado, self.pergunta, self.lendo = False, False, True

    # ------------------------------------------------------------- teclado
    def _tecla(self, e):
        t, k = self.texto, e.keysym
        # CTRL de verdade gera caractere de controle; AltGr (Ctrl+Alt no Windows) gera caractere imprimível
        if e.state & 0x4 and not (e.char and e.char.isprintable()):
            kl = k.lower()
            if kl == "c":
                if t.tag_ranges("sel"):
                    return None                              # copiar
                self._ctrl_c()
            elif kl == "l":
                self._limpar_tela()
            elif kl == "v":
                return None
            return "break"
        if k in MODIFICADORES:
            return None
        if not self.lendo:
            return "break"
        if t.compare("insert", "<", "entrada"):
            t.mark_set("insert", "end-1c")
        if k in ("Return", "KP_Enter"):
            self._enviar()
        elif k in ("BackSpace", "Left"):
            t.tag_remove("sel", "1.0", "end")
            if t.compare("insert", "<=", "entrada"):
                return "break"
            return None
        elif k == "Home":
            t.mark_set("insert", "entrada")
        elif k == "Up":
            self._historico(-1)
        elif k == "Down":
            self._historico(+1)
        elif k == "Tab":
            self._completar()
        elif k == "Escape":
            pass
        else:
            return None
        return "break"

    def _colar(self, _e):
        if self.lendo:
            try:
                linha = self.clipboard_get().replace("\r", "").split("\n")[0]
            except tk.TclError:
                return "break"
            self.texto.mark_set("insert", "end-1c")
            self.texto.insert("insert", linha)
        return "break"

    def _ctrl_c(self):
        if self.pergunta:
            self.pergunta, self.lendo = False, False
            self._escrever("^C\n")
            self.fila_entrada.put("")
        elif self.ocupado:
            pynmap.CANCEL.set()
            self._escrever("^C\n")
        else:
            self._escrever("^C\n")
            self._novo_prompt()

    def _limpar_tela(self):
        if self.lendo and not self.pergunta:
            digitado = self.texto.get("entrada", "end-1c")
            self.texto.delete("1.0", "end")
            self._novo_prompt()
            self.texto.insert("end-1c", digitado)

    def _historico(self, delta):
        novo = self.pos_nav + delta
        if not 0 <= novo <= len(self.hist_nav):
            return
        self.pos_nav = novo
        self.texto.delete("entrada", "end-1c")
        self.texto.insert("end-1c", self.hist_nav[novo] if novo < len(self.hist_nav) else "")
        self.texto.mark_set("insert", "end-1c")

    def _completar(self):
        if self.pergunta:
            return
        atual = self.texto.get("entrada", "end-1c")
        if not atual or " " in atual:
            return
        opcoes = self.interp.completar(atual.lower())
        if opcoes:
            comum = os.path.commonprefix(opcoes)
            self.texto.delete("entrada", "end-1c")
            self.texto.insert("end-1c", comum + (" " if len(opcoes) == 1 else ""))

    # ------------------------------------------------------------ execução
    def _enviar(self):
        linha = self.texto.get("entrada", "end-1c")
        self.texto.insert("end", "\n")
        self.lendo = False
        if self.pergunta:                         # resposta de perguntar()
            self.pergunta = False
            self.fila_entrada.put(linha)
            return
        linha = linha.strip()
        if not linha:
            self._novo_prompt()
            return
        self.hist_nav.append(linha)
        self.pos_nav = len(self.hist_nav)
        self.ocupado = True
        pynmap.CANCEL.clear()
        threading.Thread(target=self._trabalhar, args=(linha,), daemon=True).start()

    def _trabalhar(self, linha):
        """Thread de trabalho: stdout vai para a janela via fila (sempre na ordem)."""
        saida = _Saida(lambda texto: self.sistema.ui(self._escrever, texto))
        try:
            with contextlib.redirect_stdout(saida):
                self.interp.executar_linha(linha)
        finally:
            self.sistema.ui(self._novo_prompt)

    # --- chamados pelo interpretador (thread de trabalho) ---
    def perguntar(self, prompt):
        """Equivalente ao input(): mostra o prompt e bloqueia até o usuário dar Enter."""
        print(prompt, end="")
        self.sistema.ui(self._preparar_pergunta)
        return self.fila_entrada.get()

    def _preparar_pergunta(self):
        if self._fechado:
            return
        self._cor, self._negrito = None, False
        self._marcar_entrada()
        self.pergunta, self.lendo = True, True

    def ao_mudar_idioma(self):
        self.title(t(self.titulo_app))      # não refaz a janela: pode haver comando em execução

    def encerrar(self):
        self.sistema.ui(self.fechar)

    # -------------------------------------------------------------- fechar
    def fechar(self):
        self._fechado = True
        pynmap.CANCEL.set()
        self.fila_entrada.put("")
        super().fechar()