class Pastas:
    def executar(self):
        while True:
            print("\n---- PASTAS ----\n")
            print("1 - Home")
            print("2 - Downloads")
            print("3 - Arquivos")
            print("4 - Voltar")
            try:
                pasta = int(input("\nEscolha uma Pasta (1-4): "))
                if pasta == 1:
                    print("Você já está na Home.")
                elif pasta == 2:
                    self.downloads()
                elif pasta == 3:
                    self.arquivos()
                elif pasta == 4:
                    break
                else:
                    print("Opção inválida!")
            except ValueError:
                print("Entrada inválida!")
            except KeyboardInterrupt:
                print("\nUsuário saiu.")
                break

    def downloads(self):
        print("\nhome/pastas/downloads")
        while True:
            print("1 - Voltar para Pastas")
            print("2 - Ver info: Plataforma de Jogos")
            print("3 - Ver info: Calendario")
            try:
                usuario = int(input("(1-3): "))
                if usuario == 1:
                    break
                elif usuario == 2:
                    print("\nTamanho: 1.5GB\nDono: Você\nPermissões: Leitura/Escrita\nModificado: Agora\n")
                elif usuario == 3:
                    print("\nResolução: 500x500\nTamanho: 50MB\nDono: Você\nPermissões: Leitura/Escrita\nModificado: Agora\n")
                else:
                    print("Opção inválida!")
            except ValueError:
                print("Dados inválidos!")
            except KeyboardInterrupt:
                print("\nUsuário saiu.")
                break

    def arquivos(self):
        print("\nhome/pastas/arquivos")
        print("\n- linux-2026.2-installer-amd64.iso")
        print("- pycharm-2026.1.3.tar.gz")
        while True:
            try:
                sair = int(input("\nDigite 1 para Sair: "))
                if sair == 1:
                    break
                print("Opção inválida!")
            except ValueError:
                print("Entrada inválida!")
            except KeyboardInterrupt:
                print("\nUsuário saiu.")
                break