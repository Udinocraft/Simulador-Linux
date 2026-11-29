import random

PERGUNTAS = [
    {"pergunta": "Qual civilização antiga construiu as pirâmides de Gizé?", "opcoes": {"A": "Mesopotâmia", "B": "Egito", "C": "Grécia", "D": "Roma"}, "resposta": "B"},
    {"pergunta": "Quanto é a raiz quadrada de 144?", "opcoes": {"A": "10", "B": "11", "C": "12", "D": "14"}, "resposta": "C"},
    {"pergunta": "Qual é o símbolo químico do ouro?", "opcoes": {"A": "Ag", "B": "Au", "C": "Fe", "D": "Pb"}, "resposta": "B"},
    {"pergunta": "Qual é a unidade de medida de velocidade no SI?", "opcoes": {"A": "km/h", "B": "m/s", "C": "N", "D": "m/s²"}, "resposta": "B"},
    {"pergunta": "Qual é o maior oceano do mundo?", "opcoes": {"A": "Atlântico", "B": "Índico", "C": "Pacífico", "D": "Ártico"}, "resposta": "C"},
]


def jogar():
    print("\n---- PERGUNTA E RESPOSTA ----\n")
    perguntas = PERGUNTAS.copy()
    random.shuffle(perguntas)
    acertos = 0

    for item in perguntas:
        print("\n" + item["pergunta"])
        for letra in ["A", "B", "C", "D"]:
            print(f"{letra}) {item['opcoes'][letra]}")

        while True:
            try:
                resposta = input("Resposta (A/B/C/D): ").strip().upper()
                if resposta in ("A", "B", "C", "D"):
                    break
                print("Entrada inválida! Digite apenas A, B, C ou D.")
            except KeyboardInterrupt:
                print("\nUsuário saiu!!")
                return False

        if resposta == item["resposta"]:
            print("Correto!")
            acertos += 1
        else:
            print(f"Errado! A resposta certa era: {item['resposta']}")

    print(f"\nVocê acertou {acertos} de {len(perguntas)} perguntas.")
    return True