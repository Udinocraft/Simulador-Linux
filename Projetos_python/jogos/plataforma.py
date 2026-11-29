from jogos import adivinhacao, cara_ou_coroa, pergunta_resposta, forca, roleta_russa


class PlataformaJogos:
    def __init__(self, sistema):
        self.sistema = sistema
        self.jogos = {
            2: adivinhacao.jogar,
            3: cara_ou_coroa.jogar,
            4: pergunta_resposta.jogar,
            5: forca.jogar,
            6: roleta_russa.jogar,
        }

    def menu(self):
        while True:
            print("\n---- PLATAFORMA DE JOGOS ----\n")
            print("1 - Voltar")
            print("2 - Jogo de adivinhação")
            print("3 - Cara ou Coroa")
            print("4 - Pergunta e resposta")
            print("5 - Jogo da forca")
            print("6 - Roleta russa")

            try:
                opcao = int(input("\nEscolha uma opção (1-6): "))
                if opcao == 1:
                    break
                elif opcao in self.jogos:
                    self._rodar(self.jogos[opcao])
                else:
                    print("Opção inválida! Digite um número entre 1 e 6.")
            except ValueError:
                print("Entrada inválida! Digite apenas números.")
            except KeyboardInterrupt:
                print("\nUsuário saiu!!")
                break

    def _rodar(self, jogo):
        """Executa o jogo e pergunta se quer jogar de novo."""
        while True:
            terminou_normal = jogo()
            if not terminou_normal or not self.perguntar_continuar():
                return

    def perguntar_continuar(self):
        """Retorna True para jogar novamente, False para voltar ao menu."""
        while True:
            print("\n1 - Jogar novamente")
            print("2 - Voltar à plataforma de jogos")
            try:
                escolha = int(input("Escolha uma opção (1-2): "))
                if escolha == 1:
                    return True
                elif escolha == 2:
                    return False
                print("Opção inválida! Digite 1 ou 2.")
            except ValueError:
                print("Entrada inválida! Digite apenas números.")
            except KeyboardInterrupt:
                print("\nUsuário saiu!!")
                return False