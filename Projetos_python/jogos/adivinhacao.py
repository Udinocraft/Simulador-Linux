import random


def jogar():
    """Retorna True se o jogo terminou normalmente, False se o usuário saiu."""
    print("\n---- JOGO DE ADIVINHAÇÃO ----\n")
    numero_secreto = random.randint(1, 100)
    tentativas = 0

    while True:
        try:
            chute = int(input("Adivinhe o número entre 1 e 100: "))
            tentativas += 1
            if chute < numero_secreto:
                print("Muito baixo! Tente novamente.")
            elif chute > numero_secreto:
                print("Muito alto! Tente novamente.")
            else:
                print(f"Parabéns! Você acertou em {tentativas} tentativas.")
                return True
        except ValueError:
            print("Entrada inválida! Digite apenas números.")
        except KeyboardInterrupt:
            print("\nUsuário saiu!!")
            return False