class Calculadora:
    @staticmethod
    def executar():
        while True:
            print("\n---- CALCULADORA ----\n")
            while True:
                try:
                    num1 = float(input("Digite o primeiro número: "))
                    break
                except ValueError:
                    print("Entrada inválida! Digite apenas números.")

            while True:
                operacao = input("Escolha a operação (+, -, *, /): ").strip()
                if operacao in ['+', '-', '*', '/']:
                    break
                print("Operação inválida! Digite apenas +, -, * ou /.")

            while True:
                try:
                    num2 = float(input("Digite o segundo número: "))
                    if operacao == '/' and num2 == 0:
                        print("Erro: divisão por zero não é permitida!")
                        continue
                    break
                except ValueError:
                    print("Entrada inválida! Digite apenas números.")
                except KeyboardInterrupt:
                    print("\nUsuário saiu!")
                    return

            if operacao == '+':
                resultado = num1 + num2
            elif operacao == '-':
                resultado = num1 - num2
            elif operacao == '*':
                resultado = num1 * num2
            else:
                resultado = num1 / num2

            print(f"\nResultado: {num1} {operacao} {num2} = {resultado}\n")

            if not Calculadora._deseja_continuar():
                return

    @staticmethod
    def _deseja_continuar():
        while True:
            continuar = input("Deseja continuar na calculadora? (sim/não): ").strip().lower()
            if continuar in ['sim', 's']:
                return True
            if continuar in ['não', 'nao', 'n']:
                return False
            print("Resposta inválida! Digite 'sim' ou 'não'.")