"""Interpretador de comandos do Terminal.

Mantém os comandos do simulador (ls, cd, mkdir, neofetch...) e integra o Py-Nmap:
nmap/scan, ping, dns, service, results, export, target, config e o modo 'pynmap'.
Não conhece o Tkinter: toda a entrada/saída passa pelo objeto `io` (a janela do terminal).
"""
import random
import time
from datetime import datetime

from nucleo import pynmap
from nucleo.cores import Cores
from nucleo.pynmap import TerminalInterface


class InterpretadorComandos:
    def __init__(self, sistema, io):
        self.sistema = sistema
        self.io = io                    # precisa de: perguntar(prompt) e encerrar()
        self.fs = sistema.arquivos
        self.modo = "bash"              # "bash" ou "pynmap"
        self._bruto = ""                # argumentos como digitados (sem split)

        pynmap.Color.enabled = True     # a janela interpreta ANSI
        pynmap.SHOW_PROGRESS = False
        self.pynmap = TerminalInterface()   # configurações/resultados compartilhados

        self.comandos = {
            "help": self.cmd_help, "pwd": self.cmd_pwd, "ls": self.cmd_ls, "cd": self.cmd_cd,
            "mkdir": self.cmd_mkdir, "touch": self.cmd_touch, "cat": self.cmd_cat,
            "echo": self.cmd_echo, "rm": self.cmd_rm, "date": self.cmd_date,
            "whoami": self.cmd_whoami, "uname": self.cmd_uname, "uptime": self.cmd_uptime,
            "history": self.cmd_history, "theme": self.cmd_theme, "passwd": self.cmd_passwd,
            "sudo": self.cmd_sudo, "ifconfig": self.cmd_ifconfig, "ip": self.cmd_ifconfig,
            "matrix": self.cmd_matrix, "clear": self.cmd_clear, "calc": self.cmd_calc,
            "jogos": self.cmd_jogos, "neofetch": self.cmd_neofetch,
            "fastfetch": self.cmd_neofetch, "fetch": self.cmd_neofetch,
            # --- Py-Nmap ---
            "nmap": self.cmd_nmap, "scan": self.cmd_nmap, "ping": self.cmd_ping,
            "dns": self._rede("dns"), "service": self._rede("service"),
            "results": self._rede("results"), "export": self._rede("export"),
            "target": self._rede("target"), "config": self._rede("config"),
            "pynmap": self.cmd_pynmap,
        }

    # ------------------------------------------------------------ interface
    def prompt(self):
        if self.modo == "pynmap":
            return f"{Cores.VERMELHO}{Cores.NEGRITO}pynmap{Cores.RESET}> "
        s, cor = self.sistema, self.sistema.tema_cor
        caminho = "/".join(self.fs.caminho_atual)
        return (f"{cor}┌──({Cores.NEGRITO}{s.usuario}㉿{s.hostname}{Cores.RESET}"
                f"{cor})-[{Cores.AZUL}{Cores.NEGRITO}{caminho}{Cores.RESET}{cor}]\n"
                f"└─$ {Cores.RESET}")

    def banner(self):
        cor = self.sistema.tema_cor
        print(f"""{cor}{Cores.NEGRITO}
╔═══════════════════════════════════════════════════════════════════╗
║  LINUX TERMINAL v3.0  |  'help' = comandos  |  'nmap' = Py-Nmap  ║
╚═══════════════════════════════════════════════════════════════════╝{Cores.RESET}""")

    def completar(self, prefixo):
        base = list(self.pynmap.handlers) + ["exit"] if self.modo == "pynmap" else list(self.comandos) + ["exit"]
        return sorted(c for c in set(base) if c.startswith(prefixo))

    def executar_linha(self, entrada):
        """Executa uma linha digitada. Roda numa thread de trabalho (pode bloquear)."""
        entrada = entrada.strip()
        if not entrada:
            return
        try:
            if self.modo == "pynmap":
                if self.pynmap.dispatch(entrada) is False:
                    self.modo = "bash"
                return

            self.sistema.historico_comandos.append(entrada)
            partes = entrada.split()
            cmd, args = partes[0].lower(), partes[1:]
            self._bruto = entrada.split(None, 1)[1] if len(partes) > 1 else ""
            if cmd == "exit":
                self.io.encerrar()
                return
            handler = self.comandos.get(cmd)
            if handler:
                handler(args)
            else:
                print(f"{Cores.VERMELHO}bash: {cmd}: comando não encontrado. Digite 'help'.{Cores.RESET}")
        except (ValueError, ConnectionError) as e:
            print(f"{Cores.VERMELHO}[-] {e}{Cores.RESET}")
        except OSError as e:
            print(f"{Cores.VERMELHO}[-] Erro de sistema/rede: {e}{Cores.RESET}")
        except Exception as e:  # noqa: BLE001
            print(f"{Cores.VERMELHO}[-] Erro inesperado: {e!r}{Cores.RESET}")

    # ---------------------------------------------------------------- ajuda
    def cmd_help(self, args):
        cor = self.sistema.tema_cor
        print(f"""
{Cores.NEGRITO}{cor}=== COMANDOS DISPONÍVEIS ==={Cores.RESET}
{Cores.AMARELO}Navegação & Arquivos:{Cores.RESET}
  ls [-la]          Lista arquivos e pastas do diretório atual
  pwd               Mostra o caminho completo atual
  cd <pasta>        Entra em uma pasta ('cd ..' volta, 'cd ~' vai para a home)
  mkdir <nome>      Cria uma nova pasta
  touch <arquivo>   Cria um arquivo vazio
  cat <arquivo>     Exibe o conteúdo de um arquivo
  echo <txt> > <arq> Escreve texto dentro de um arquivo
  rm <nome>         Remove um arquivo ou pasta

{Cores.AMARELO}Sistema & Personalização:{Cores.RESET}
  neofetch / fetch  Informações detalhadas do sistema
  uname -a | uptime | whoami | date | history
  passwd            Altera a senha de login da sessão
  theme <cor>       ciano | verde | magenta | azul | amarelo
  clear             Limpa a tela (ou CTRL+L)   |   CTRL+C interrompe um comando

{Cores.AMARELO}Rede & Py-Nmap (varredura TCP real — use só em alvos autorizados):{Cores.RESET}
  nmap <alvo> [-p 1-1024] [-F] [-T0..5] [-v] [-r] [-o arq.json|csv|txt]
                    Varredura de portas com detecção de serviço/banner
                    alvo = IP, domínio, URL, host:porta ou CIDR (192.168.0.0/30)
  nmap              Varre os alvos configurados (padrão: scanme.nmap.org)
  nmap -h           Ajuda completa do Py-Nmap
  ping <host> [porta]  TCP ping com estatísticas (padrão porta 80)
  dns <host>        Resolve nome -> IP e DNS reverso
  service <porta|nome> Consulta porta <-> serviço (ex.: service 443)
  target add|remove|list|clear   Gerencia a lista de alvos
  results [all]     Mostra a última varredura   |   export <arq>  Exporta resultado
  config save|load  Salva/carrega configurações
  pynmap            Entra no shell do Py-Nmap (set, show, history, scan...; 'exit' sai)
  ifconfig / ip     Interfaces de rede (simulado)

{Cores.AMARELO}Aplicativos & Diversão:{Cores.RESET}
  calc              Abre a calculadora (no navegador)
  jogos             Abre a plataforma de jogos
  matrix            Chuva de caracteres estilo Matrix (CTRL+C para sair)
  exit              Fecha o terminal
""")

    # ------------------------------------------- comandos herdados do terminal
    def cmd_pwd(self, args):
        caminho = self.fs.caminho_atual
        extra = "/" + "/".join(caminho[1:]) if len(caminho) > 1 else ""
        print("/home/" + self.sistema.usuario + extra)

    def cmd_ls(self, args):
        dir_atual = self.fs.obter_diretorio_atual()
        mostrar_ocultos = "-a" in args or "-la" in args or "-al" in args
        detalhado = "-l" in args or "-la" in args or "-al" in args

        itens = list(dir_atual.keys())
        if not mostrar_ocultos:
            itens = [i for i in itens if not i.startswith(".")]

        if not itens:
            print(f"{Cores.CINZA}(diretório vazio){Cores.RESET}")
            return

        for item in itens:
            if isinstance(dir_atual[item], dict):
                nome_fmt = f"{Cores.AZUL}{Cores.NEGRITO}{item}/{Cores.RESET}"
                perm = "drwxr-xr-x"
            elif item.endswith((".app", ".sh")):
                nome_fmt = f"{Cores.VERDE}{Cores.NEGRITO}{item}{Cores.RESET}"
                perm = "-rwxr-xr-x"
            elif item.endswith((".iso", ".tar.gz", ".zip")):
                nome_fmt = f"{Cores.VERMELHO}{item}{Cores.RESET}"
                perm = "-rw-r--r--"
            else:
                nome_fmt = item
                perm = "-rw-r--r--"

            if detalhado:
                print(f"{Cores.CINZA}{perm}  {self.sistema.usuario}  {Cores.RESET}{nome_fmt}")
            else:
                print(nome_fmt, end="   ")
        if not detalhado:
            print()

    def cmd_cd(self, args):
        if not args or args[0] == "~":
            self.fs.caminho_atual = ["~"]
        elif args[0] == "..":
            if len(self.fs.caminho_atual) > 1:
                self.fs.caminho_atual.pop()
        else:
            destino = args[0].rstrip("/")
            dir_atual = self.fs.obter_diretorio_atual()
            if destino in dir_atual and isinstance(dir_atual[destino], dict):
                self.fs.caminho_atual.append(destino)
            elif destino in dir_atual:
                print(f"{Cores.VERMELHO}bash: cd: {destino}: Não é um diretório{Cores.RESET}")
            else:
                print(f"{Cores.VERMELHO}bash: cd: {destino}: Arquivo ou diretório inexistente{Cores.RESET}")

    def cmd_mkdir(self, args):
        if not args:
            print("mkdir: operando faltando")
            return
        nome = args[0]
        dir_atual = self.fs.obter_diretorio_atual()
        if nome in dir_atual:
            print(f"{Cores.VERMELHO}mkdir: não foi possível criar '{nome}': Arquivo já existe{Cores.RESET}")
        else:
            dir_atual[nome] = {}
            print(f"{Cores.VERDE}Diretório '{nome}' criado.{Cores.RESET}")

    def cmd_touch(self, args):
        if not args:
            print("touch: operando de arquivo faltando")
            return
        dir_atual = self.fs.obter_diretorio_atual()
        if args[0] not in dir_atual:
            dir_atual[args[0]] = ""

    def cmd_cat(self, args):
        if not args:
            print("cat: informe o nome do arquivo")
            return
        nome = args[0]
        dir_atual = self.fs.obter_diretorio_atual()
        if nome not in dir_atual:
            print(f"{Cores.VERMELHO}cat: {nome}: Arquivo ou diretório inexistente{Cores.RESET}")
        elif isinstance(dir_atual[nome], dict):
            print(f"{Cores.VERMELHO}cat: {nome}: É um diretório{Cores.RESET}")
        else:
            print(dir_atual[nome] if dir_atual[nome] else f"{Cores.CINZA}(arquivo vazio){Cores.RESET}")

    def cmd_echo(self, args):
        if ">" in args:
            idx = args.index(">")
            texto = " ".join(args[:idx]).strip('"').strip("'")
            if idx + 1 < len(args):
                self.fs.obter_diretorio_atual()[args[idx + 1]] = texto
            else:
                print("Erro de sintaxe perto de '>'")
        else:
            print(" ".join(args).strip('"').strip("'"))

    def cmd_rm(self, args):
        if not args:
            print("rm: operando faltando")
            return
        nome = args[0].rstrip("/")
        dir_atual = self.fs.obter_diretorio_atual()
        if nome in dir_atual:
            del dir_atual[nome]
            print(f"{Cores.AMARELO}'{nome}' removido.{Cores.RESET}")
        else:
            print(f"{Cores.VERMELHO}rm: não foi possível remover '{nome}': Arquivo ou diretório inexistente{Cores.RESET}")

    def cmd_date(self, args):
        print(datetime.now().strftime("%d/%m/%Y %H:%M:%S"))

    def cmd_whoami(self, args):
        print(self.sistema.usuario)

    def cmd_uname(self, args):
        if "-a" in args:
            print(f"Linux {self.sistema.hostname} 6.11.6-arch1-1 #1 SMP PREEMPT_DYNAMIC x86_64 GNU/Linux")
        else:
            print("Linux")

    def cmd_uptime(self, args):
        print(f" {datetime.now().strftime('%H:%M:%S')} up {self.sistema.formatar_uptime()},  1 user,  load average: 0.14, 0.09, 0.05")

    def cmd_history(self, args):
        for idx, item in enumerate(self.sistema.historico_comandos, start=1):
            print(f" {Cores.CINZA}{idx:3d}{Cores.RESET}  {item}")

    def cmd_theme(self, args):
        temas = {
            "ciano": Cores.CIANO,
            "verde": Cores.VERDE,
            "magenta": Cores.MAGENTA,
            "azul": Cores.AZUL,
            "amarelo": Cores.AMARELO,
        }
        if args and args[0].lower() in temas:
            self.sistema.tema_cor = temas[args[0].lower()]
            print(f"{self.sistema.tema_cor}Tema alterado para {args[0].lower()}!{Cores.RESET}")
        else:
            print("Uso: theme <ciano | verde | magenta | azul | amarelo>")

    def cmd_clear(self, args):
        print("\033[H\033[J", end="")

    def cmd_neofetch(self, args):
        s = self.sistema
        c = s.tema_cor
        print(f"""
{c}        .---.          {Cores.NEGRITO}{s.usuario}@{s.hostname}{Cores.RESET}
{c}       /     \\         {Cores.CINZA}----------------{Cores.RESET}
{c}      | ()_() |        {c}OS:{Cores.RESET} Arch Linux Custom x86_64
{c}      |  (_)  |        {c}Kernel:{Cores.RESET} 6.11.6-arch1-1
{c}     /  `---'  \\       {c}Uptime:{Cores.RESET} {s.formatar_uptime()}
{c}    / /       \\ \\      {c}Packages:{Cores.RESET} 1250 (pacman), 15 (flatpak)
{c}   / / |     | \\ \\     {c}Shell:{Cores.RESET} bash 5.2.37
{c}  / /  |     |  \\ \\    {c}WM/DE:{Cores.RESET} Custom Terminal / Python
{c} ( (   |_____|   ) )   {c}CPU:{Cores.RESET} Ryzen 5 5600GT (12) @ 4.40GHz
{c}  \\_\\  /     \\  /_/    {c}Memory:{Cores.RESET} 2048MiB / 16384MiB
{c}    `-'       `-'      {Cores.VERMELHO}███{Cores.VERDE}███{Cores.AMARELO}███{Cores.AZUL}███{Cores.MAGENTA}███{Cores.CIANO}███{Cores.RESET}
""")

    def cmd_ifconfig(self, args):
        print(f"""{Cores.NEGRITO}lo:{Cores.RESET} flags=73<UP,LOOPBACK,RUNNING>  mtu 65536
        inet 127.0.0.1  netmask 255.0.0.0

{Cores.NEGRITO}wlan0:{Cores.RESET} flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet {Cores.VERDE}192.168.1.42{Cores.RESET}  netmask 255.255.255.0  broadcast 192.168.1.255
        ether 00:1a:2b:3c:4d:5e  txqueuelen 1000  (Ethernet)""")

    # ---------------------------------------------------- sudo / passwd
    def cmd_passwd(self, args):
        nova_senha = self.io.perguntar("Digite a nova senha (mínimo 8 caracteres): ").strip()
        if len(nova_senha) >= 8:
            self.sistema.senha_final = nova_senha
            print(f"{Cores.VERDE}passwd: senha atualizada com sucesso.{Cores.RESET}")
        else:
            print(f"{Cores.VERMELHO}Senha muito curta! Operação cancelada.{Cores.RESET}")

    def cmd_sudo(self, args):
        self.io.perguntar(f"{Cores.VERMELHO}[sudo] senha para {self.sistema.usuario}: {Cores.RESET}")
        print(f"{Cores.VERMELHO}{self.sistema.usuario} não está no arquivo sudoers. Este incidente será reportado.{Cores.RESET}")

    # --------------------------------------------------------- Py-Nmap
    def _rede(self, nome):
        def executar(args):
            self.pynmap.dispatch(f"{nome} {self._bruto}".strip())
        return executar

    def cmd_nmap(self, args):
        if args and args[0] in ("-h", "--help", "help"):
            self.pynmap.cmd_help("")
            return
        pynmap.CANCEL.clear()
        self.pynmap.cmd_scan(self._bruto)

    def cmd_ping(self, args):
        pynmap.CANCEL.clear()
        self.pynmap.cmd_ping(self._bruto or "8.8.8.8")

    def cmd_pynmap(self, args):
        self.pynmap.banner()
        self.modo = "pynmap"

    # ------------------------------------------------------------ extras
    def cmd_matrix(self, args):
        print(f"{Cores.VERDE}Iniciando Matrix (CTRL+C para sair)...{Cores.RESET}")
        time.sleep(0.7)
        caracteres = "01アイウエオカキクケコサシスセソタチツテトナニヌネノ"
        pynmap.CANCEL.clear()
        while not pynmap.CANCEL.is_set():
            linha = "".join(random.choice(caracteres) if random.random() > 0.65 else " " for _ in range(70))
            print(f"{Cores.VERDE}{linha}{Cores.RESET}")
            time.sleep(0.06)
        print(f"{Cores.RESET}Matrix encerrada.")

    def cmd_calc(self, args):
        self.sistema.ui(self.sistema.abrir_app, "navegador", pagina="calculadora")

    def cmd_jogos(self, args):
        self.sistema.ui(self.sistema.abrir_app, "navegador", pagina="jogos")