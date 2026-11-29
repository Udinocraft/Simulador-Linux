import random


def jogar():
    print("\n---- CARA OU COROA ----\n")
    print("1 - Cara")
    print("2 - Coroa")

    while True:
        try:
            escolha = int(input("Escolha (1-2): "))
            if escolha in [1, 2]:
                break
            print("Opção inválida! Digite 1 ou 2.")
        except ValueError:
            print("Entrada inválida! Digite apenas números.")
        except KeyboardInterrupt:
            print("\nUsuário saiu!!")
            return False

    resultado = random.randint(1, 2)
    print("\nResultado: Cara!" if resultado == 1 else "\nResultado: Coroa!")
    print("Você acertou!" if escolha == resultado else "Você errou!")
    return True