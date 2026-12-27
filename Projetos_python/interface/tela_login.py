"""Tela de login: fundo cinza, campo branco arredondado e a senha gerada logo abaixo."""
import tkinter as tk

from interface.tema import fonte_mono, fonte_ui, retangulo_arredondado
from nucleo.idiomas import t

CINZA = "#4d4d52"
VERMELHO = "#b3121b"
LIMITE = 5


class TelaLogin(tk.Frame):
    def __init__(self, master, sistema):
        super().__init__(master, bg=CINZA)
        self.sistema = sistema
        self.tentativa = 0
        self.bloqueado = False
        self._fundos = [self]          # widgets cujo fundo muda para vermelho no bloqueio

        self.centro = tk.Frame(self, bg=CINZA)
        self.centro.place(relx=0.5, rely=0.5, anchor="center")
        self._fundos.append(self.centro)

        self._label(t("Simulador Linux"), 30, True, "white")
        self._label(t("Tela de login"), 12, False, "#d0d0d4").pack_configure(pady=(0, 26))

        # campo branco com bordas arredondadas
        self.caixa = tk.Canvas(self.centro, width=380, height=54, bg=CINZA, highlightthickness=0, bd=0)
        self.caixa.pack()
        self._fundos.append(self.caixa)
        retangulo_arredondado(self.caixa, 2, 2, 378, 52, 24, fill="white", outline="")
        self.entrada = tk.Entry(self.caixa, show="•", font=fonte_ui(15), bd=0, bg="white", fg="#222",
                                insertbackground="#222", justify="center", highlightthickness=0,
                                disabledbackground="white")
        self.caixa.create_window(190, 27, window=self.entrada, width=320, height=30)
        self.entrada.bind("<Return>", lambda e: self.entrar())

        # botão arredondado
        self.botao = tk.Canvas(self.centro, width=160, height=42, bg=CINZA, highlightthickness=0, cursor="hand2")
        self.botao.pack(pady=(16, 6))
        self._fundos.append(self.botao)
        self._forma_botao = retangulo_arredondado(self.botao, 2, 2, 158, 40, 18, fill="#2b2b2f", outline="")
        self.botao.create_text(80, 21, text=t("Entrar"), fill="white", font=fonte_ui(12, True))
        self.botao.bind("<Button-1>", lambda e: self.entrar())
        self.botao.bind("<Enter>", lambda e: self.botao.itemconfigure(self._forma_botao, fill="#1b1b1e"))
        self.botao.bind("<Leave>", lambda e: self.botao.itemconfigure(self._forma_botao, fill="#2b2b2f"))

        self.lbl_tentativa = self._label(t("Tentativa {n}/{total}", n=1, total=LIMITE), 11, False, "#d0d0d4")
        self.lbl_msg = self._label(" ", 11, True, "#ffb3b3")

        # senha gerada, em branco, logo abaixo
        self._label(t("Sua senha gerada (clique para copiar):"), 10, False, "#d0d0d4").pack_configure(pady=(22, 2))
        self.lbl_senha = self._label(self.sistema.senha_final, 17, True, "white", mono=True)
        self.lbl_senha.configure(cursor="hand2")
        self.lbl_senha.bind("<Button-1>", self._copiar)

        self.entrada.focus_set()

    # ------------------------------------------------------------ helpers
    def _label(self, texto, tam, negrito, cor, mono=False):
        lbl = tk.Label(self.centro, text=texto, bg=CINZA, fg=cor,
                       font=fonte_mono(tam, negrito) if mono else fonte_ui(tam, negrito))
        lbl.pack(pady=2)
        self._fundos.append(lbl)
        return lbl

    def _copiar(self, _e=None):
        self.clipboard_clear()
        self.clipboard_append(self.sistema.senha_final)
        self.lbl_msg.configure(text=t("Senha copiada!"), fg="#d6ffd6")

    def _tremer(self, passos=(14, -14, 10, -10, 5, -5, 0), i=0):
        if i < len(passos):
            self.centro.place_configure(x=passos[i])
            self.after(30, self._tremer, passos, i + 1)

    # -------------------------------------------------------------- lógica
    def entrar(self):
        if self.bloqueado:
            return
        tentativa = self.entrada.get()
        self.tentativa += 1
        if tentativa == self.sistema.senha_final:
            self.sistema.linux()
            return

        self.entrada.delete(0, "end")
        if self.tentativa >= LIMITE:
            self._bloquear()
            return
        self.lbl_tentativa.configure(text=t("Tentativa {n}/{total}", n=self.tentativa + 1, total=LIMITE))
        self.lbl_msg.configure(text=t("Senha incorreta, tente novamente."), fg="#ffb3b3")
        self._tremer()

    def _bloquear(self):
        """Limite de tentativas: tela vermelha e o programa fecha sozinho."""
        self.bloqueado = True
        self.entrada.configure(state="disabled")
        for w in self._fundos:
            w.configure(bg=VERMELHO)
        self.lbl_tentativa.configure(text=t("Tentativa {n}/{total}", n=LIMITE, total=LIMITE))
        self.lbl_msg.configure(text=t("Você excedeu o limite de tentativas."), fg="white")
        self.after(2500, self.sistema.sair)