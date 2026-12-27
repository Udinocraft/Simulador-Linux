"""Página do banco (roda dentro do Navegador): saldo e extrato na moeda do idioma atual."""
import tkinter as tk

from interface import icones
from interface.tema import BG_APP, BG_PAINEL, TEXTO_SUAVE, fonte_ui
from nucleo import idiomas
from nucleo.idiomas import dinheiro, t

VERDE_BANCO = "#14532d"
LINHAS_EXTRATO = 9


class PaginaBanco(tk.Frame):
    def __init__(self, master, sistema):
        super().__init__(master, bg=BG_APP, padx=60, pady=18)
        conta, pais = sistema.banco.conta, idiomas.dados()

        topo = tk.Frame(self, bg=BG_APP)
        topo.pack(fill="x")
        logo = tk.Canvas(topo, width=52, height=52, bg=BG_APP, highlightthickness=0)
        logo.pack(side="left")
        icones.banco(logo, 26, 26, 46)
        tk.Label(topo, text=t("Banco do Simulador"), bg=BG_APP, fg="white", font=fonte_ui(20, True)).pack(side="left", padx=12)

        cartao = tk.Frame(self, bg=VERDE_BANCO, padx=22, pady=14)
        cartao.pack(fill="x", pady=(12, 10))
        tk.Label(cartao, text=t("Saldo disponível"), bg=VERDE_BANCO, fg="#c8ecd4", font=fonte_ui(11)).pack(anchor="w")
        tk.Label(cartao, text=dinheiro(conta.saldo), bg=VERDE_BANCO, fg="white", font=fonte_ui(30, True)).pack(anchor="w")

        dados = tk.Frame(self, bg=BG_APP)
        dados.pack(fill="x")
        for c, (rotulo, valor) in enumerate(((t("País"), t(pais.pais)), (t("Moeda"), t(pais.moeda)),
                                             (t("Salário mínimo"), dinheiro(pais.salario)))):
            dados.columnconfigure(c, weight=1, uniform="dados")
            caixa = tk.Frame(dados, bg=BG_PAINEL, padx=12, pady=8)
            caixa.grid(row=0, column=c, sticky="nsew", padx=(0 if c == 0 else 8, 0))
            tk.Label(caixa, text=rotulo, bg=BG_PAINEL, fg=TEXTO_SUAVE, font=fonte_ui(9)).pack(anchor="w")
            tk.Label(caixa, text=valor, bg=BG_PAINEL, fg="white", font=fonte_ui(12, True)).pack(anchor="w")

        tk.Label(self, text=t("Extrato da conta"), bg=BG_APP, fg="white", font=fonte_ui(13, True)).pack(anchor="w", pady=(16, 6))
        for descricao, item, valor in conta.extrato[:LINHAS_EXTRATO]:
            linha = tk.Frame(self, bg=BG_PAINEL, padx=12, pady=4)
            linha.pack(fill="x", pady=1)
            texto = t(descricao, item=t(item)) if item else t(descricao)
            tk.Label(linha, text=texto, bg=BG_PAINEL, fg="white", font=fonte_ui(10)).pack(side="left")
            tk.Label(linha, text=("+" if valor > 0 else "") + dinheiro(valor), bg=BG_PAINEL,
                     fg="#8fe3a0" if valor > 0 else "#ff8a8a", font=fonte_ui(10, True)).pack(side="right")
