"""Ponto de entrada do Simulador Linux."""
from nucleo.gerador_senha import GeradorSenha
from nucleo.sistema_operacional import SistemaOperacional


def main():
    senha_final = GeradorSenha.gerar_senha_segura(tamanho=12)
    print(f"\n[SISTEMA] Sua senha de acesso é: {senha_final}\n")

    os_simulado = SistemaOperacional(senha_final)
    os_simulado.autenticacao()


if __name__ == "__main__":
    main()