"""Calculadora gráfica (roda dentro do Navegador). Mantém a regra da original:
operações + - × ÷ e divisão por zero bloqueada."""
import tkinter as tk

from interface.tema import BG_APP, BG_CLARO, BG_PAINEL, DESTAQUE, Botao, fonte_ui
from nucleo.idiomas import t

TECLAS = [["C", "←", "±", "÷"], ["7", "8", "9", "×"], ["4", "5", "6", "−"], ["1", "2", "3", "+"], ["0", ".", "="]]
OPERADORES = {"÷", "×", "−", "+"}
TECLADO = {"*": "×", "/": "÷", "-": "−", "+": "+"}


class Calculadora(tk.Frame):
    def __init__(self, master, sistema=None):
        super().__init__(master, bg=BG_APP, padx=18, pady=16)
        self._reiniciar()

        visor = tk.Frame(self, bg=BG_PAINEL, padx=12, pady=8)
        visor.pack(fill="x")
        self.lbl_expr = tk.Label(visor, text=" ", bg=BG_PAINEL, fg="#9a9aa5", anchor="e", font=fonte_ui(12))
        self.lbl_expr.pack(fill="x")
        self.lbl_valor = tk.Label(visor, text="0", bg=BG_PAINEL, fg="white", anchor="e", font=fonte_ui(34, True))
        self.lbl_valor.pack(fill="x")

        grade = tk.Frame(self, bg=BG_APP)
        grade.pack(pady=(12, 0))
        for r, linha in enumerate(TECLAS):
            for c, tecla in enumerate(linha):
                span = 2 if (tecla == "0") else 1
                col = c + 1 if (r == 4 and c > 0) else c   # na última linha o "0" ocupa 2 colunas
                cor = DESTAQUE if tecla in OPERADORES or tecla == "=" else (BG_CLARO if tecla not in ("C", "←", "±") else "#45454f")
                b = Botao(grade, tecla, lambda t=tecla: self.pressionar(t), bg=cor, fonte=fonte_ui(16, True), width=3, pady=10)
                b.grid(row=r, column=col, columnspan=span, padx=4, pady=4, sticky="nsew")
        for c in range(4):
            grade.columnconfigure(c, weight=1, uniform="col")

        self.bind("<Key>", self._tecla)
        self.bind("<Button-1>", lambda e: self.focus_set())
        self.focus_set()

    # --------------------------------------------------------------- estado
    def _reiniciar(self):
        self.valor, self.acumulado, self.op = "0", None, None
        self.novo, self.erro, self.expr = True, False, " "

    @staticmethod
    def _fmt(v):
        return f"{v:.10g}"

    def _atualizar(self):
        self.lbl_valor.configure(text=self.valor, fg="#ff8a8a" if self.erro else "white",
                                 font=fonte_ui(34 if len(self.valor) <= 11 else 22, True))
        self.lbl_expr.configure(text=self.expr)

    def _erro(self, mensagem):
        self._reiniciar()
        self.erro, self.valor = True, mensagem

    # ------------------------------------------------------------- operações
    def pressionar(self, t):
        if t.isdigit() or t == ".":
            self._digito(t)
        elif t in OPERADORES:
            self._operador(t)
        elif t == "=":
            self._igual()
        elif t == "C":
            self._reiniciar()
        elif t == "←":
            if not self.novo and not self.erro:
                self.valor = self.valor[:-1] if len(self.valor) > 1 and self.valor != "-0" else "0"
                if self.valor in ("", "-"):
                    self.valor = "0"
        elif t == "±" and not self.erro and self.valor not in ("0", "0."):
            self.valor = self.valor[1:] if self.valor.startswith("-") else "-" + self.valor
        self._atualizar()

    def _digito(self, d):
        if self.erro:
            self._reiniciar()
        if self.novo:
            self.valor, self.novo = ("0." if d == "." else d), False
        elif d == "." and "." in self.valor:
            return
        elif len(self.valor) < 15:
            self.valor = d if self.valor == "0" and d != "." else self.valor + d

    def _aplicar(self):
        a, b = self.acumulado, float(self.valor)
        if self.op == "÷" and b == 0:
            self._erro(t("Erro: divisão por zero!"))
            return False
        r = {"+": a + b, "−": a - b, "×": a * b, "÷": a / b if b else 0}[self.op]
        self.acumulado, self.valor, self.novo = r, self._fmt(r), True
        return True

    def _operador(self, op):
        if self.erro:
            return
        if self.op is not None and not self.novo:
            if not self._aplicar():
                return
        else:
            self.acumulado = float(self.valor)
        self.op, self.novo = op, True
        self.expr = f"{self._fmt(self.acumulado)} {op}"

    def _igual(self):
        if self.erro or self.op is None:
            return
        a, b, op = self.acumulado, float(self.valor), self.op
        if self._aplicar():
            self.expr = f"{self._fmt(a)} {op} {self._fmt(b)} ="
            self.op = None

    def _tecla(self, e):
        c, k = e.char, e.keysym
        if c.isdigit() or c in ".,":
            self.pressionar("." if c == "," else c)
        elif c in TECLADO:
            self.pressionar(TECLADO[c])
        elif k in ("Return", "KP_Enter") or c == "=":
            self.pressionar("=")
        elif k == "BackSpace":
            self.pressionar("←")
        elif k == "Escape" or c.lower() == "c":
            self.pressionar("C")