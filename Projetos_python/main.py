"""Ponto de entrada do Simulador Linux (interface gráfica com Tkinter)."""
import tkinter as tk

from nucleo.gerador_senha import GeradorSenha
from nucleo.sistema_operacional import SistemaOperacional


def main():
    senha_final = GeradorSenha.gerar_senha_segura(tamanho=12)
    print(f"\n[SISTEMA] Sua senha de acesso é: {senha_final}\n")

    root = tk.Tk()
    root.title("Simulador Linux")
    root.geometry("1100x700")
    root.minsize(900, 640)

    os_simulado = SistemaOperacional(senha_final, root)
    os_simulado.autenticacao()
    root.mainloop()


if __name__ == "__main__":
    main()