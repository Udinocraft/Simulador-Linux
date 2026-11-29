from aplicativos.calculadora import Calculadora
from jogos.plataforma import PlataformaJogos


class Navegador:
    def __init__(self, sistema):
        self.sistema = sistema

    def executar(self):
        while True:
            print("\n------ NAVEGADOR ------\n")
            print("1 - Voltar")
            print("2 - Calculadora")
            print("3 - Plataforma de jogos")

            try:
                usuario = int(input("Qual opção deseja ir: "))
                if usuario == 1:
                    break
                elif usuario == 2:
                    Calculadora.executar()
                elif usuario == 3:
                    PlataformaJogos(self.sistema).menu()
                else:
                    print("Opção inválida!")
            except ValueError:
                print("Entrada inválida!")
            except KeyboardInterrupt:
                print("\nUsuário saiu.")
                break