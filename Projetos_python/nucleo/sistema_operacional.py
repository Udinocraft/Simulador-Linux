import time

from nucleo.cores import Cores
from nucleo.sistema_arquivos import SistemaArquivos
from aplicativos.navegador import Navegador
from aplicativos.terminal import Terminal
from aplicativos.calendario import Calendario
from aplicativos.pastas import Pastas
from aplicativos.relogio import Relogio


class SistemaOperacional:
    def __init__(self, senha_final):
        self.senha_final = senha_final
        self.usuario = "usuario"
        self.hostname = "linux-pc"
        self.inicio_sessao = time.time()
        self.tema_cor = Cores.CIANO
        self.historico_comandos = []
        self.arquivos = SistemaArquivos()

    def formatar_uptime(self):
        segundos = int(time.time() - self.inicio_sessao)
        horas, resto = divmod(segundos, 3600)
        minutos, seg = divmod(resto, 60)
        return f"{horas}h {minutos}m {seg}s"

    def autenticacao(self):
        print(f"\n{Cores.CIANO}---- TELA DE LOGIN ----{Cores.RESET}")
        for i in range(5):
            try:
                tentativa = input(f"Tentativa {i+1}/5 - Informe sua senha: ")
                if tentativa == self.senha_final:
                    print(f"\n{Cores.VERDE}Acesso concedido!{Cores.RESET}")
                    self.linux()
                    break
                print(f"{Cores.VERMELHO}Senha incorreta, tente novamente.{Cores.RESET}")
            except KeyboardInterrupt:
                print("\nUsuário saiu.")
                return
        else:
            print(f"\n{Cores.VERMELHO}Você excedeu o limite de tentativas.{Cores.RESET}")

    def linux(self):
        while True:
            print(f"\n{Cores.CIANO}---- LINUX ----{Cores.RESET}\n")
            print("1 - Bloquear sessão / Voltar ao login")
            print("2 - Navegador")
            print("3 - Terminal")
            print("4 - Calendário")
            print("5 - Pastas")
            print("6 - Relógio")

            try:
                opcao = int(input("Escolha uma opção: "))
                if opcao == 1:
                    break
                elif opcao == 2:
                    Navegador(self).executar()
                elif opcao == 3:
                    Terminal(self).executar()
                elif opcao == 4:
                    Calendario().executar()
                elif opcao == 5:
                    Pastas().executar()
                elif opcao == 6:
                    Relogio().executar()
                else:
                    print("Opção inválida!")
            except ValueError:
                print("Por favor, digite um número válido.")
            except KeyboardInterrupt:
                print("\nUsuário saiu.")
                break