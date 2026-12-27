import queue
import time
import traceback

from nucleo import idiomas
from nucleo.banco import Banco
from nucleo.cores import Cores
from nucleo.sistema_arquivos import SistemaArquivos
from nucleo.idiomas import t
from aplicativos.calendario import Calendario
from aplicativos.configuracoes import Configuracoes
from aplicativos.navegador import Navegador
from aplicativos.pastas import Pastas
from aplicativos.relogio import Relogio
from aplicativos.terminal import Terminal
from interface.area_trabalho import AreaTrabalho
from interface.tela_login import TelaLogin


class SistemaOperacional:
    """Estado global da sessão + controle das telas (login / área de trabalho) e janelas."""

    APLICATIVOS = {
        "pastas": Pastas,
        "navegador": Navegador,
        "terminal": Terminal,
        "calendario": Calendario,
        "configuracoes": Configuracoes,
    }

    def __init__(self, senha_final, root):
        self.senha_final = senha_final
        self.root = root
        self.usuario = "usuario"
        self.hostname = "linux-pc"
        self.inicio_sessao = time.time()
        self.tema_cor = Cores.CIANO
        self.historico_comandos = []
        self.arquivos = SistemaArquivos()
        self.relogio = Relogio()
        self.banco = Banco()
        self.skins_cobra = {"classica"}     # skins já compradas no jogo da cobrinha
        self.skin_cobra = "classica"        # skin em uso
        self.recorde_cobra = 0
        self.janelas = {}
        self.tela = None
        self._fila_ui = queue.Queue()
        self.root.after(20, self._bombear)

    # ------------------------------------------------ ponte thread -> Tkinter
    def ui(self, funcao, *args, **kwargs):
        """Agenda `funcao` para rodar na thread da interface (seguro chamar de qualquer thread)."""
        self._fila_ui.put((funcao, args, kwargs))

    def _bombear(self):
        try:
            while True:
                funcao, args, kwargs = self._fila_ui.get_nowait()
                try:
                    funcao(*args, **kwargs)
                except Exception:  # noqa: BLE001 - um erro de UI não pode parar a fila
                    traceback.print_exc()
        except queue.Empty:
            pass
        finally:
            try:
                self.root.after(20, self._bombear)
            except Exception:  # noqa: BLE001 - janela principal já destruída
                pass

    # ---------------------------------------------------------------- sessão
    def formatar_uptime(self):
        segundos = int(time.time() - self.inicio_sessao)
        horas, resto = divmod(segundos, 3600)
        minutos, seg = divmod(resto, 60)
        return f"{horas}h {minutos}m {seg}s"

    def _mostrar(self, classe):
        if self.tela is not None:
            self.tela.destroy()
        self.tela = classe(self.root, self)
        self.tela.pack(fill="both", expand=True)

    def autenticacao(self):
        """Tela de login (5 tentativas; ao estourar, fica vermelha e o programa fecha)."""
        self._mostrar(TelaLogin)

    def linux(self):
        """Área de trabalho."""
        self._mostrar(AreaTrabalho)

    def bloquear(self):
        for janela in list(self.janelas.values()):
            janela.fechar()
        self.autenticacao()

    def mudar_idioma(self, codigo):
        """Troca idioma/moeda e atualiza a área de trabalho e as janelas abertas."""
        if codigo == idiomas.atual():
            return
        idiomas.definir(codigo)
        self.root.title(t("Simulador Linux"))
        self._mostrar(type(self.tela))
        for janela in list(self.janelas.values()):
            janela.ao_mudar_idioma()

    def sair(self):
        self.root.destroy()

    # -------------------------------------------------------------- janelas
    def abrir_app(self, nome, **opcoes):
        janela = self.janelas.get(nome)
        if janela is not None and janela.winfo_exists():
            janela.deiconify()
            janela.lift()
            janela.focus_force()
            if opcoes.get("pagina") and hasattr(janela, "ir"):
                janela.ir(opcoes["pagina"])
            return janela
        antes = set(self.root.winfo_children())
        try:
            janela = self.APLICATIVOS[nome](self, **opcoes)
        except Exception as erro:  # noqa: BLE001
            traceback.print_exc()
            for w in set(self.root.winfo_children()) - antes:   # remove a janela pela metade
                w.destroy()
            from tkinter import messagebox
            messagebox.showerror(t("Erro"), t("Não foi possível abrir '{nome}':", nome=nome) + f"\n{erro!r}")
            return None
        self.janelas[nome] = janela
        return janela