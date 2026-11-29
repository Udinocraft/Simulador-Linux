class SistemaArquivos:
    """Sistema de arquivos virtual em memória."""

    def __init__(self):
        self.raiz = {
            "~": {
                "Arquivos": {
                    "linux-2026.2-installer-amd64.iso": "[Imagem ISO - 4.2 GB]",
                    "pycharm-2026.1.3.tar.gz": "[Pacote Compactado - 680 MB]"
                },
                "Downloads": {
                    "Plataforma_de_Jogos.app": "[Executável - 1.5 GB]",
                    "Calendario.app": "[Executável - 50 MB]"
                },
                "Documentos": {
                    "notas.txt": "Bem-vindo ao Simulador Linux!\nUse 'help' para explorar todos os comandos disponíveis.",
                    "rede.conf": "INTERFACE=wlan0\nIP=192.168.1.42\nDNS=1.1.1.1"
                },
                ".bashrc": "# Configuração do Shell\nalias ll='ls -la'\nexport EDITOR=nano"
            }
        }
        self.caminho_atual = ["~"]

    def obter_diretorio_atual(self):
        ref = self.raiz
        for pasta in self.caminho_atual:
            ref = ref[pasta]
        return ref