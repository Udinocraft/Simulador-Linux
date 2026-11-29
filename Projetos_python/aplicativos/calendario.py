import calendar


class Calendario:
    def executar(self):
        while True:
            print("\n---- CALENDARIO ----\n")
            try:
                mes = int(input("Escolha um mês (1-12): "))
                ano = int(input("Coloque o ano: "))

                if 1 <= mes <= 12:
                    print("\nSeu Calendário:\n")
                    print(calendar.month(ano, mes))
                else:
                    print("Inválido! Selecione meses apenas de 1 a 12.")
                    continue

                print("1 - Voltar ao Linux")
                print("2 - Continuar no Calendário")
                usuario = int(input("Escolha: "))

                if usuario == 1:
                    break
                elif usuario == 2:
                    continue
                else:
                    print("Opção inválida.")
            except ValueError:
                print("Dados informados incorretamente.")
            except KeyboardInterrupt:
                print("\nUsuário saiu.")
                break