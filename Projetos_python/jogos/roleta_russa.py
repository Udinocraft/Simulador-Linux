import random
import time


def _mostrar_regras():
    print("\n---- ROLETA RUSSA ----\n")
    print("Regras:")
    print("- Um tambor de 6 posições contém apenas 1 bala.")
    print("- Se você atirar em SI MESMO e NÃO for a bala, você ganha OUTRA JOGADA.")
    print("- Se você atirar em SI MESMO e FOR a bala, você MORRE e perde o jogo.")
    print("- Se você atirar na MÁQUINA e NÃO for a bala, passa a vez para ela.")
    print("- Se você atirar na MÁQUINA e FOR a bala, você VENCE!")
    print("- A máquina seguirá as mesmas regras no turno dela.")
    print("-" * 50)


def _escolher_alvo():
    while True:
        try:
            escolha = int(input(
                "Escolha seu alvo:\n[1] Atirar em si mesmo\n[2] Atirar na máquina\nDigite sua opção (1 ou 2): "))
            if escolha in [1, 2]:
                return escolha
            print(" Opção inválida! Digite apenas 1 ou 2.")
        except ValueError:
            print(" Entrada inválida! Por favor, digite um número inteiro (1 ou 2).")


def jogar():
    _mostrar_regras()

    bala = random.randint(1, 6)
    posicao_atual = 1

    try:
        while True:
            print("\n--- Turno do Jogador ---")
            print(f"O tambor está na posição {posicao_atual} de 6.")

            escolha = _escolher_alvo()

            print("Puxando o gatilho...")
            time.sleep(1)

            if posicao_atual == bala:
                print(" *BANG!*")
                if escolha == 1:
                    print(" A bala estava aqui. Você atirou em si mesmo e morreu. Fim de jogo!")
                else:
                    print(" A bala estava aqui! A máquina levou o tiro e explodiu. VOCÊ VENCEU!")
                return True

            print(" *Clique seco...* Nenhuma bala nesta câmara.")
            posicao_atual += 1
            if escolha == 1:
                print(" Sorte sua! Como você atirou em si mesmo e sobreviveu, você joga de novo!")
                continue
            print("A máquina sobreviveu ao seu tiro. Passando a vez...")

            # Turno da máquina (joga de novo se atirar em si e sobreviver)
            while True:
                print("\n--- Turno da Máquina ---")
                time.sleep(1.5)

                escolha_maquina = random.choice([1, 2])
                if escolha_maquina == 1:
                    print(" A máquina decidiu apontar a arma para ELA MESMA!")
                else:
                    print(" A máquina apontou a arma para VOCÊ!")

                print("A máquina puxa o gatilho...")
                time.sleep(1)

                if posicao_atual == bala:
                    print(" *BANG!*")
                    if escolha_maquina == 1:
                        print(" A bala estava na vez dela! A máquina atirou nela mesma e morreu. VOCÊ VENCEU!")
                    else:
                        print(" A bala estava na câmara. A máquina atirou em você e você morreu. Fim de jogo!")
                    return True

                print(" *Clique seco...* A máquina teve sorte.")
                posicao_atual += 1
                if escolha_maquina == 1:
                    print("A máquina sobreviveu atirando nela mesma e ganhou mais uma jogada!")
                    continue
                print("Você sobreviveu ao tiro da máquina. O jogo continua!")
                break
    except KeyboardInterrupt:
        print("\nUsuário saiu!!")
        return False