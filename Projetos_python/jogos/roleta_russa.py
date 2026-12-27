import random
import tkinter as tk

from interface.tema import BG_APP, BG_CLARO, BG_PAINEL, DESTAQUE, VERDE, Botao, fonte_mono, fonte_ui
from jogos.base import JogoBase
from nucleo.idiomas import t

REGRAS = ("Regras: um tambor de 6 posições tem apenas 1 bala. Atirar em SI e não ser a bala = outra jogada. "
          "Atirar em SI e ser a bala = você morre. Atirar na MÁQUINA e não ser a bala = passa a vez. "
          "Atirar na MÁQUINA e ser a bala = você VENCE! A máquina segue as mesmas regras.")


class JogoRoletaRussa(JogoBase):
    TITULO = "Roleta Russa"

    def __init__(self, master):
        super().__init__(master)
        tk.Label(self, text=t(REGRAS), bg=BG_APP, fg="#9a9aa5", font=fonte_ui(9), wraplength=520, justify="left").pack()
        self.tambor = tk.Canvas(self, width=330, height=56, bg=BG_APP, highlightthickness=0)
        self.tambor.pack(pady=6)
        self.log = tk.Text(self, height=9, width=62, bg=BG_PAINEL, fg="white", bd=0, highlightthickness=0,
                           font=fonte_mono(10), wrap="word", state="disabled", padx=8, pady=6)
        self.log.pack()
        for nome, cor in (("ok", "#8fe3a0"), ("mal", "#ff8a8a"), ("info", "#9a9aa5"), ("bang", "#ffd479")):
            self.log.tag_configure(nome, foreground=cor)
        linha = tk.Frame(self, bg=BG_APP)
        linha.pack(pady=8)
        self.b_si = Botao(linha, t("Atirar em si mesmo"), lambda: self.atirar(1), bg=DESTAQUE)
        self.b_si.pack(side="left", padx=6)
        self.b_maq = Botao(linha, t("Atirar na máquina"), lambda: self.atirar(2), bg="#3b6fd4")
        self.b_maq.pack(side="left", padx=6)
        self.b_novo = Botao(linha, t("Novo jogo"), self.novo, bg=BG_CLARO)
        self.b_novo.pack(side="left", padx=6)
        self.novo()

    # ------------------------------------------------------------ utilidades
    def _log(self, texto, estilo=""):
        self.log.configure(state="normal")
        self.log.insert("end", texto + "\n", estilo)
        self.log.configure(state="disabled")
        self.log.see("end")

    def _travar(self, travar):
        for b in (self.b_si, self.b_maq):
            b.ativar(not travar)

    def _tambor(self, revelar=False):
        c = self.tambor
        c.delete("all")
        for i in range(1, 7):
            x = 30 + (i - 1) * 54
            cor = BG_CLARO
            if i < self.pos:
                cor = "#555"
            if i == self.pos and not self.fim:
                cor = "#ffd479"
            if revelar and i == self.bala:
                cor = "#d4202a"
            c.create_oval(x - 20, 8, x + 20, 48, fill=cor, outline="#777", width=2)
            c.create_text(x, 28, text=str(i), fill="black" if cor in ("#ffd479",) else "white", font=fonte_ui(11, True))

    # ---------------------------------------------------------------- jogo
    def novo(self):
        self.bala = random.randint(1, 6)
        self.pos = 1
        self.fim = False
        self.log.configure(state="normal")
        self.log.delete("1.0", "end")
        self.log.configure(state="disabled")
        self._log(t("--- Turno do Jogador ---"), "info")
        self._log(t("Escolha seu alvo."), "info")
        self._travar(False)
        self._tambor()

    def _terminar(self, texto, venceu):
        self.fim = True
        self._log(texto, "ok" if venceu else "mal")
        self._tambor(revelar=True)
        self._travar(True)

    def atirar(self, alvo):
        if self.fim:
            return
        self._travar(True)
        self._log(t("Você aponta para si mesmo... puxando o gatilho...") if alvo == 1
                  else t("Você aponta para a máquina... puxando o gatilho..."), "info")
        self.depois(900, self._resolver_jogador, alvo)

    def _resolver_jogador(self, alvo):
        if self.pos == self.bala:
            self._log(t("*BANG!*"), "bang")
            if alvo == 1:
                self._terminar(t("A bala estava aqui. Você atirou em si mesmo e morreu. Fim de jogo!"), False)
            else:
                self._terminar(t("A bala estava aqui! A máquina levou o tiro e explodiu. VOCÊ VENCEU!"), True)
            return
        self._log(t("*Clique seco...* Nenhuma bala nesta câmara."), "info")
        self.pos += 1
        self._tambor()
        if alvo == 1:
            self._log(t("Sorte sua! Você sobreviveu e joga de novo!"), "ok")
            self._travar(False)
        else:
            self._log(t("A máquina sobreviveu ao seu tiro. Passando a vez..."), "info")
            self.depois(1300, self._turno_maquina)

    def _turno_maquina(self):
        self._log("\n" + t("--- Turno da Máquina ---"), "info")
        escolha = random.choice([1, 2])
        self._log(t("A máquina decidiu apontar a arma para ELA MESMA!") if escolha == 1
                  else t("A máquina apontou a arma para VOCÊ!"), "info")
        self._log(t("A máquina puxa o gatilho..."), "info")
        self.depois(1100, self._resolver_maquina, escolha)

    def _resolver_maquina(self, escolha):
        if self.pos == self.bala:
            self._log(t("*BANG!*"), "bang")
            if escolha == 1:
                self._terminar(t("A máquina atirou nela mesma e morreu. VOCÊ VENCEU!"), True)
            else:
                self._terminar(t("A máquina atirou em você e você morreu. Fim de jogo!"), False)
            return
        self._log(t("*Clique seco...* A máquina teve sorte."), "info")
        self.pos += 1
        self._tambor()
        if escolha == 1:
            self._log(t("A máquina sobreviveu atirando nela mesma e ganhou mais uma jogada!"), "info")
            self.depois(1300, self._turno_maquina)
        else:
            self._log(t("Você sobreviveu ao tiro da máquina. O jogo continua!"), "ok")
            self._log("\n" + t("--- Turno do Jogador ---"), "info")
            self._travar(False)