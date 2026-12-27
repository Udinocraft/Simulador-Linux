import calendar
import tkinter as tk
from datetime import date
from tkinter import ttk

from interface.janela import JanelaApp
from interface.tema import BG_APP, BG_PAINEL, VERDE, Botao, fonte_ui
from nucleo.idiomas import t

MESES = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto",
         "Setembro", "Outubro", "Novembro", "Dezembro"]
DIAS = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]


class Calendario(JanelaApp):
    def __init__(self, sistema):
        super().__init__(sistema, "calendario", "Calendário", 470, 500)
        hoje = date.today()
        self.mes, self.ano = hoje.month, hoje.year
        self._montar()

    def _montar(self):
        topo = tk.Frame(self, bg=BG_APP, pady=12)
        topo.pack(fill="x", padx=14)
        Botao(topo, "‹", lambda: self._mover(-1), bg=BG_PAINEL, fonte=fonte_ui(14, True), padx=12, pady=4).pack(side="left")
        self.cb_mes = ttk.Combobox(topo, values=[t(m) for m in MESES], state="readonly", width=11, font=fonte_ui(12))
        self.cb_mes.pack(side="left", padx=(10, 6))
        self.cb_mes.bind("<<ComboboxSelected>>", lambda e: self._escolhido())
        self.sp_ano = tk.Spinbox(topo, from_=1, to=9999, width=6, font=fonte_ui(12), justify="center",
                                 command=self._escolhido)
        self.sp_ano.pack(side="left")
        self.sp_ano.bind("<Return>", lambda e: self._escolhido())
        Botao(topo, "›", lambda: self._mover(+1), bg=BG_PAINEL, fonte=fonte_ui(14, True), padx=12, pady=4).pack(side="left", padx=(10, 0))
        Botao(topo, t("Hoje"), self._hoje, bg=VERDE, pady=4).pack(side="right")

        self.titulo = tk.Label(self, bg=BG_APP, fg="white", font=fonte_ui(18, True))
        self.titulo.pack(pady=(2, 8))

        self.grade = tk.Frame(self, bg=BG_APP)
        self.grade.pack(padx=14, pady=4)
        for c, nome in enumerate(DIAS):
            tk.Label(self.grade, text=t(nome), width=5, bg=BG_APP, fg="#9a9aa5" if c < 5 else "#ff8a8a",
                     font=fonte_ui(11, True)).grid(row=0, column=c, padx=2, pady=4)
        self.celulas = [[tk.Label(self.grade, width=5, height=2, bg=BG_PAINEL, fg="white", font=fonte_ui(12))
                         for _ in range(7)] for _ in range(6)]
        for r, linha in enumerate(self.celulas):
            for c, cel in enumerate(linha):
                cel.grid(row=r + 1, column=c, padx=2, pady=2)
        self.lbl_aviso = tk.Label(self, text="", bg=BG_APP, fg="#ff8a8a", font=fonte_ui(10))
        self.lbl_aviso.pack()
        self._desenhar()

    def _desenhar(self):
        self.cb_mes.current(self.mes - 1)
        self.sp_ano.delete(0, "end")
        self.sp_ano.insert(0, str(self.ano))
        self.titulo.configure(text=t("{mes} de {ano}", mes=t(MESES[self.mes - 1]), ano=self.ano))
        semanas = calendar.monthcalendar(self.ano, self.mes)
        hoje = date.today()
        for r, linha in enumerate(self.celulas):
            for c, cel in enumerate(linha):
                dia = semanas[r][c] if r < len(semanas) else 0
                if not dia:
                    cel.configure(text="", bg=BG_APP)
                    continue
                eh_hoje = (self.ano, self.mes, dia) == (hoje.year, hoje.month, hoje.day)
                cel.configure(text=str(dia), bg=VERDE if eh_hoje else BG_PAINEL,
                              fg="white" if (eh_hoje or c < 5) else "#ff8a8a")

    def _mover(self, delta):
        self.mes += delta
        if self.mes < 1:
            self.mes, self.ano = 12, self.ano - 1
        elif self.mes > 12:
            self.mes, self.ano = 1, self.ano + 1
        self.ano = max(1, min(9999, self.ano))
        self.lbl_aviso.configure(text="")
        self._desenhar()

    def _escolhido(self):
        try:
            ano = int(self.sp_ano.get())
            if not 1 <= ano <= 9999:
                raise ValueError
        except ValueError:
            self.lbl_aviso.configure(text=t("Ano inválido! Use um número de 1 a 9999."))
            return
        self.lbl_aviso.configure(text="")
        self.ano, self.mes = ano, self.cb_mes.current() + 1
        self._desenhar()

    def _hoje(self):
        hoje = date.today()
        self.mes, self.ano = hoje.month, hoje.year
        self.lbl_aviso.configure(text="")
        self._desenhar()