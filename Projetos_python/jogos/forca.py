import random

PALAVRAS = ["python", "programacao", "computador", "teclado", "linux", "terminal"]


def jogar():
    print("\n---- JOGO DA FORCA ----\n")
    palavra = random.choice(PALAVRAS)
    letras_descobertas = ["_"] * len(palavra)
    tentativas_restantes = 6
    letras_tentadas = set()

    while tentativas_restantes > 0 and "_" in letras_descobertas:
        print("\nPalavra: " + " ".join(letras_descobertas))
        print(f"Tentativas restantes: {tentativas_restantes}")

        try:
            letra = input("Digite uma letra: ").strip().lower()
        except KeyboardInterrupt:
            print("\nUsuário saiu!!")
            return False

        if len(letra) != 1 or not letra.isalpha():
            print("Entrada inválida! Digite apenas uma letra.")
            continue

        if letra in letras_tentadas:
            print("Você já tentou essa letra!")
            continue

        letras_tentadas.add(letra)

        if letra in palavra:
            for i, l in enumerate(palavra):
                if l == letra:
                    letras_descobertas[i] = letra
        else:
            tentativas_restantes -= 1
            print("Letra incorreta!")

    if "_" not in letras_descobertas:
        print(f"\nParabéns! Você acertou a palavra: {palavra}")
    else:
        print(f"\nVocê perdeu! A palavra era: {palavra}")
    return True