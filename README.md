# 🐧 Linux Simulator

**A Linux-Inspired Desktop Environment Developed with Python**

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Project](https://img.shields.io/badge/Project-Linux%20Simulator-2563eb?style=for-the-badge)](https://github.com/Udinocraft/Simulador-Linux)
[![Interface](https://img.shields.io/badge/Interface-GUI%20%2B%20CLI-16a34a?style=for-the-badge)](#-interface-gráfica)
[![Network](https://img.shields.io/badge/Network-Py--Nmap-red?style=for-the-badge)](#-integração-py-nmap)
[![Languages](https://img.shields.io/badge/Languages-PT--BR%20%7C%20EN--UK-16a34a?style=for-the-badge)](#-languages)

---

# 🇧🇷 Português

## 1. Sobre o Projeto

O **Linux Simulator** é um projeto educacional desenvolvido em Python que reproduz elementos de um ambiente operacional inspirado no Linux.

Inicialmente desenvolvido como uma aplicação de linha de comando (CLI), o projeto permitia interagir com um sistema virtual, executar comandos, navegar por diretórios, manipular arquivos e utilizar diferentes ferramentas.

Com sua evolução, recebeu uma interface gráfica (GUI) própria, transformando a experiência de utilização e aproximando o ambiente de um desktop Linux.

A aplicação atualmente reúne:

- Interface gráfica com área de trabalho própria.
- Sistema de login e bloqueio de sessão.
- Terminal interativo com comandos personalizados.
- Integração com Py-Nmap para análise de redes.
- Navegador com aplicações internas.
- Calculadora e plataforma de jogos.
- Calendário e relógios internacionais.
- Gerenciador de arquivos e diretórios virtuais.

O desenvolvimento tem como objetivo aplicar conhecimentos de Python, programação orientada a objetos (POO), estruturas de dados, lógica de programação, modularização, desenvolvimento de interfaces gráficas e cibersegurança.

## 2. Interface gráfica

Uma das maiores atualizações do projeto foi a implementação de uma interface gráfica própria utilizando Tkinter.

O ambiente possui uma área de trabalho com papel de parede personalizado, ícones interativos, janelas independentes e aplicações integradas.

### Navegador e ambiente desktop

![Navegador do Linux Simulator](assets/1000107790.png)

### Terminal com integração Py-Nmap

![Terminal do Linux Simulator](assets/1000107789.png)

### Tela de login e bloqueio

![Tela de login do Linux Simulator](assets/1000107787.png)

### Componentes da interface

| Componente | Descrição |
|---|---|
| Área de trabalho | Ambiente principal com ícones e papel de parede. |
| Tela de login | Autenticação por senha. |
| Bloqueio de sessão | Proteção da sessão por autenticação. |
| Terminal | Terminal gráfico com comandos personalizados. |
| Navegador | Aplicação com páginas internas. |
| Janelas | Execução de aplicações em janelas independentes. |
| Relógios | Exibição de horários de diferentes regiões. |

## 3. Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| 🔐 Autenticação | Sistema de login com validação de senha e limite de tentativas. |
| 💻 Terminal interativo | Interface CLI com comandos inspirados no Linux. |
| 🖥️ Interface gráfica | Desktop desenvolvido com Tkinter. |
| 📁 Sistema de arquivos | Criação, navegação, leitura e remoção de arquivos e diretórios virtuais. |
| 🎨 Personalização | Alteração das cores do terminal. |
| 📜 Histórico | Registro dos comandos executados durante a sessão. |
| 🌐 Py-Nmap | Varredura TCP e identificação de portas e serviços. |
| 🔎 Análise de rede | Identificação de informações de portas, serviços e banners disponíveis. |
| 🖥️ Informações do sistema | Exibição de informações do ambiente simulado. |
| 🔑 Gerador de senhas | Geração e validação de senhas utilizando o módulo `secrets`. |
| 🧮 Calculadora | Operações matemáticas básicas. |
| 🌍 Navegador | Aplicação de navegação com páginas internas. |
| 🎮 Plataforma de jogos | Cinco jogos interativos. |
| 📅 Calendário | Exibição de calendários por mês e ano. |
| 🌎 Relógio internacional | Horários de diferentes regiões do mundo. |
| 📂 Gerenciador de pastas | Navegação pelas áreas virtuais de arquivos e downloads. |
| 🟢 Efeito Matrix | Animação textual executada no terminal. |

## 4. Terminal e comandos

O terminal é um dos principais componentes do projeto.

Sua interface gráfica apresenta um prompt personalizado, saída organizada, histórico de comandos e execução de operações.

Além dos comandos tradicionais simulados, o terminal recebeu integração com o Py-Nmap, permitindo realizar operações reais de análise de portas TCP.

### Navegação e gerenciamento de arquivos

| Comando | Descrição |
|---|---|
| `help` | Exibe os comandos disponíveis. |
| `pwd` | Exibe o caminho atual. |
| `ls` | Lista arquivos e diretórios. |
| `ls -la` | Exibe arquivos ocultos e informações detalhadas. |
| `cd <pasta>` | Acessa um diretório. |
| `cd ..` | Retorna ao diretório anterior. |
| `cd ~` | Retorna ao diretório inicial. |
| `mkdir <nome>` | Cria um diretório. |
| `touch <arquivo>` | Cria um arquivo vazio. |
| `cat <arquivo>` | Exibe o conteúdo de um arquivo. |
| `echo <texto> > <arquivo>` | Escreve conteúdo em um arquivo. |
| `rm <nome>` | Remove um arquivo ou diretório. |

### Sistema e personalização

| Comando | Descrição |
|---|---|
| `whoami` | Exibe o usuário atual. |
| `uname` | Exibe o nome do sistema simulado. |
| `uname -a` | Exibe informações fictícias do sistema e kernel. |
| `uptime` | Exibe o tempo de atividade da sessão. |
| `neofetch` | Exibe informações e representação visual do sistema. |
| `fastfetch` | Executa a apresentação simulada de informações. |
| `fetch` | Exibe informações do ambiente simulado. |
| `passwd` | Permite alterar a senha da sessão. |
| `sudo` | Apresenta uma resposta simulada de autorização. |
| `theme <cor>` | Altera a cor do terminal. |
| `history` | Exibe o histórico de comandos. |
| `clear` | Limpa visualmente o terminal. |
| `date` | Exibe a data e o horário. |
| `exit` | Encerra o terminal. |

**Cores disponíveis:** `ciano`, `verde`, `magenta`, `azul` e `amarelo`.

### Rede e Py-Nmap

| Comando | Descrição |
|---|---|
| `ifconfig` | Exibe informações de rede simuladas. |
| `ip` | Exibe informações de rede simuladas. |
| `ping <host>` | Apresenta respostas de conectividade simuladas. |
| `nmap <alvo>` | Executa uma varredura TCP utilizando o Py-Nmap. |
| `matrix` | Inicia uma animação de caracteres no terminal. |
| `calc` | Abre a calculadora. |
| `jogos` | Abre a plataforma de jogos. |

**Importante:** os comandos `ifconfig`, `ip` e `ping` representam funcionalidades simuladas. O comando `nmap`, por sua vez, utiliza o módulo Py-Nmap para realizar comunicação e varreduras TCP reais.

## 5. Integração Py-Nmap

Uma das principais atualizações técnicas do Linux Simulator foi a integração do Py-Nmap diretamente ao terminal gráfico.

Anteriormente, as ferramentas de rede apresentavam informações simuladas. Com a nova implementação, o terminal passou a executar varreduras TCP reais.

O módulo foi desenvolvido em Python e integrado ao interpretador de comandos.

### Recursos implementados

- TCP Connect Scan.
- Identificação de portas abertas.
- Identificação de portas fechadas.
- Identificação de portas filtradas.
- Associação de portas a serviços conhecidos.
- Detecção de banners e versões quando disponíveis.
- Identificação do estado do host.
- Exibição de latência.
- Configuração de intensidade da varredura.
- Execução concorrente utilizando threads.

### Exemplo de utilização

```bash
nmap 127.0.0.1 -p 22,80,8080 -T4
```

O terminal apresenta um relatório organizado contendo informações sobre o alvo, portas identificadas, serviços, latência e versões detectadas.

### Exemplo de resultado

```text
Iniciando Py-Nmap

Alvo: 127.0.0.1

PORTA      ESTADO     SERVIÇO
22/tcp     open       ssh
80/tcp     open       http
8080/tcp   closed     http-proxy

Host está ativo.

2 portas abertas.
1 porta fechada.
```

*Resultado ilustrativo.*

**Segurança:** utilize o scanner somente em equipamentos próprios, laboratórios ou redes para as quais você possui autorização explícita. As varreduras realizam comunicação real com os alvos.

## 6. Aplicações complementares

Além do terminal, o Linux Simulator disponibiliza diferentes aplicações integradas ao ambiente gráfico.

### 🌍 Navegador

Aplicação gráfica com páginas internas acessíveis pela barra de endereço.

Atualmente disponibiliza:

- Página inicial.
- Calculadora.
- Plataforma de jogos.

Os endereços internos utilizam o formato `navegador://`.

### 🧮 Calculadora

Implementa operações matemáticas básicas:

- Adição.
- Subtração.
- Multiplicação.
- Divisão.

### 🎮 Plataforma de jogos

O ambiente possui cinco jogos:

1. Jogo de adivinhação.
2. Cara ou coroa.
3. Perguntas e respostas.
4. Jogo da forca.
5. Roleta russa simulada.

A roleta russa é exclusivamente uma simulação textual.

### 📅 Calendário

Permite selecionar um mês e um ano para visualizar sua organização.

### 🌎 Relógio internacional

O ambiente disponibiliza horários de diferentes regiões:

| Cidade / Região | País |
|---|---|
| Brasília | 🇧🇷 Brasil |
| Pequim | 🇨🇳 China |
| Moscou | 🇷🇺 Rússia |
| Paris | 🇫🇷 França |
| Washington | 🇺🇸 Estados Unidos |

### 📂 Gerenciador de pastas

Permite navegar pelas áreas virtuais de arquivos e downloads disponibilizadas pelo simulador.

## 7. Sistema de arquivos virtual

O simulador possui um sistema de arquivos próprio, implementado utilizando estruturas de dados do Python.

O ambiente permite:

- Criar diretórios.
- Criar arquivos.
- Navegar entre pastas.
- Listar arquivos e diretórios.
- Consultar conteúdos de arquivos.
- Escrever informações em arquivos.
- Remover arquivos e diretórios.
- Visualizar arquivos ocultos.

Os arquivos e diretórios são armazenados em estruturas de dados durante a execução do programa.

Portanto, as alterações não representam modificações no sistema de arquivos real do computador.

## 8. Arquitetura e organização do código

O projeto passou por uma reorganização estrutural para separar as responsabilidades de cada componente.

A arquitetura utiliza módulos independentes para aplicações, jogos e componentes centrais.

Com a implementação da interface gráfica, o projeto também passou a contar com componentes responsáveis pela apresentação visual e pelo gerenciamento das aplicações.

### Estrutura do projeto

```text
Simulador-Linux/
│
├── assets/
│   ├── 1000107790.png
│   ├── 1000107789.png
│   └── 1000107787.png
│
├── Projetos_python/
│   │
│   ├── aplicativos/
│   │   ├── calculadora.py
│   │   ├── calendario.py
│   │   ├── navegador.py
│   │   ├── pastas.py
│   │   ├── relogio.py
│   │   └── terminal.py
│   │
│   ├── jogos/
│   │   ├── adivinhacao.py
│   │   ├── cara_ou_coroa.py
│   │   ├── forca.py
│   │   ├── pergunta_resposta.py
│   │   ├── plataforma.py
│   │   └── roleta_russa.py
│   │
│   ├── nucleo/
│   │   ├── cores.py
│   │   ├── gerador_senha.py
│   │   ├── sistema_arquivos.py
│   │   └── sistema_operacional.py
│   │
│   └── main.py
│
├── Reports/
│   ├── imagens/
│   ├── Relatorio-Simulador-Linux-PT-BR.md
│   └── Report-Simulador-Linux-EN-UK.md
│
└── README.md
```

*Observação: a árvore apresenta a organização dos módulos documentados, não necessariamente todos os arquivos internos da versão atual.*

### Responsabilidade dos módulos

| Diretório / Arquivo | Responsabilidade |
|---|---|
| `aplicativos/` | Agrupa as aplicações do ambiente. |
| `terminal.py` | Gerencia o terminal e seus comandos. |
| `calculadora.py` | Implementa a calculadora. |
| `calendario.py` | Implementa o calendário. |
| `navegador.py` | Implementa o navegador. |
| `pastas.py` | Gerencia a navegação pelas pastas virtuais. |
| `relogio.py` | Implementa o relógio. |
| `jogos/` | Agrupa os jogos disponíveis. |
| `plataforma.py` | Gerencia o acesso aos jogos. |
| `nucleo/` | Reúne os componentes centrais. |
| `cores.py` | Define os códigos de cores. |
| `gerador_senha.py` | Gera e valida senhas. |
| `sistema_arquivos.py` | Implementa o sistema de arquivos virtual. |
| `sistema_operacional.py` | Gerencia o ambiente principal e seus componentes. |

## 9. Tecnologias e conceitos utilizados

| Tecnologia / Conceito | Aplicação |
|---|---|
| Python 3 | Linguagem principal. |
| Tkinter | Desenvolvimento da interface gráfica. |
| Programação Orientada a Objetos | Organização das funcionalidades. |
| Modularização | Separação do código em módulos. |
| Threading | Execução concorrente de operações. |
| Socket | Comunicação TCP e análise de portas. |
| DNS | Resolução de nomes. |
| `secrets` | Geração de senhas. |
| `random` | Mecânicas dos jogos. |
| `calendar` | Geração de calendários. |
| `datetime` | Manipulação de datas e horários. |
| `zoneinfo` | Manipulação de fusos horários. |
| `time` | Controle de intervalos. |
| `json` | Organização de dados. |
| `csv` | Manipulação de dados tabulares. |
| CLI | Interface de linha de comando. |
| GUI | Interface gráfica. |

## 10. Como executar

### Requisitos

- Python 3.9 ou superior.
- Tkinter disponível na instalação do Python.
- Terminal compatível com aplicações Python.

Caso o Tkinter não esteja instalado em distribuições baseadas em Debian ou Ubuntu:

```bash
sudo apt install python3-tk
```

### Clonar o repositório

```bash
git clone https://github.com/Udinocraft/Simulador-Linux.git
```

### Acessar a pasta do projeto

```bash
cd Simulador-Linux/Projetos_python
```

### Executar

```bash
python3 main.py
```

Ao iniciar, o programa apresenta a tela de autenticação e gera uma senha de acesso para a sessão.

A senha também é apresentada no terminal utilizado para iniciar a aplicação.

## 11. Relatórios e documentação

O repositório disponibiliza relatórios técnicos em português e inglês, documentando o desenvolvimento e as tecnologias utilizadas.

### 🇧🇷 Português

[📄 Relatório do Simulador Linux - PT-BR](Reports/Relatorio-Simulador-Linux-PT-BR.md)

### 🇬🇧 English

[📄 Linux Simulator Report - EN-GB](Reports/Report-Simulador-Linux-EN-UK.md)

## 12. Limitações da simulação

O Linux Simulator é um ambiente educacional desenvolvido em Python. Apesar de reproduzir elementos de um desktop Linux, existem limitações importantes:

- Não é um sistema operacional real.
- Não utiliza o kernel Linux para inicialização.
- Não possui bootloader próprio.
- Não executa um shell Linux nativo.
- O sistema de arquivos virtual não substitui o sistema de arquivos real.
- Algumas informações de hardware e kernel são fictícias.
- Algumas ferramentas de rede são simuladas.
- O Py-Nmap realiza varreduras TCP reais.
- A interface gráfica depende do Tkinter.

Essas limitações fazem parte da proposta educacional do projeto.

## 13. Objetivos futuros

O projeto possui potencial de expansão para além de um ambiente educacional desenvolvido em Python.

Entre as possibilidades futuras estão:

- Expansão da arquitetura utilizando C, Bash e Python.
- Desenvolvimento de novas aplicações.
- Aprimoramento do gerenciamento de arquivos.
- Integração de ferramentas adicionais de cibersegurança.
- Desenvolvimento de recursos de administração de sistemas.
- Estudos sobre o kernel Linux e arquitetura de sistemas operacionais.
- Pesquisa e desenvolvimento de uma distribuição Linux própria.

A possibilidade de desenvolver uma distribuição independente baseada no kernel Linux representa uma direção futura de pesquisa e evolução do projeto, não uma funcionalidade já implementada.

## 14. Objetivo educacional

O Linux Simulator reúne conhecimentos de desenvolvimento de software, interfaces gráficas, sistemas operacionais, redes e cibersegurança.

Seu desenvolvimento permite explorar como diferentes componentes de um ambiente computacional podem ser projetados, implementados e integrados utilizando programação.

Mais do que simular um terminal, o projeto busca evoluir para um ambiente cada vez mais completo, modular e extensível.

---

# 🇬🇧 English (UK)

## 1. About the Project

**Linux Simulator** is an educational Python project that recreates elements of a Linux-inspired operating environment.

Initially developed as a Command-Line Interface (CLI) application, the project allowed users to interact with a virtual system, execute commands, navigate directories, manage files and use different tools.

As the project evolved, it received its own Graphical User Interface (GUI), transforming the user experience into a desktop-like environment.

The application currently brings together:

- A custom graphical desktop.
- Login and session-locking system.
- Interactive terminal with custom commands.
- Py-Nmap integration for network analysis.
- Browser with internal applications.
- Calculator and games platform.
- Calendar and international clocks.
- Virtual file and directory manager.

The project aims to apply knowledge of Python, Object-Oriented Programming (OOP), data structures, programming logic, modularisation, graphical interface development and cybersecurity.

## 2. Graphical Interface

One of the project's major updates was the implementation of its own graphical interface using Tkinter.

The environment features a desktop with a custom wallpaper, interactive icons, independent windows and integrated applications.

### Browser and Desktop Environment

![Linux Simulator Browser](assets/1000107790.png)

### Terminal with Py-Nmap Integration

![Linux Simulator Terminal](assets/1000107789.png)

### Login and Lock Screen

![Linux Simulator Login Screen](assets/1000107787.png)

### Interface Components

| Component | Description |
|---|---|
| Desktop | Main environment with icons and wallpaper. |
| Login screen | Password-based authentication. |
| Session locking | Protects the session through authentication. |
| Terminal | Graphical terminal with custom commands. |
| Browser | Application with internal pages. |
| Windows | Applications running in independent windows. |
| Clocks | Displays times from different regions. |

## 3. Features

| Feature | Description |
|---|---|
| 🔐 Authentication | Login system with password validation and limited attempts. |
| 💻 Interactive terminal | CLI featuring Linux-inspired commands. |
| 🖥️ Graphical interface | Desktop developed using Tkinter. |
| 📁 File system | Creation, navigation, reading and removal of virtual files and directories. |
| 🎨 Customisation | Terminal colour customisation. |
| 📜 Command history | Records commands executed during the session. |
| 🌐 Py-Nmap | TCP scanning and identification of ports and services. |
| 🔎 Network analysis | Identification of port information, services and available banners. |
| 🖥️ System information | Displays information about the simulated environment. |
| 🔑 Password generator | Password generation and validation using Python's `secrets` module. |
| 🧮 Calculator | Basic mathematical operations. |
| 🌍 Browser | Browsing application with internal pages. |
| 🎮 Games platform | Five interactive games. |
| 📅 Calendar | Calendar display by month and year. |
| 🌎 International clock | Time displays for different regions around the world. |
| 📂 Folder manager | Navigation through virtual file and download directories. |
| 🟢 Matrix effect | Terminal-based animation. |

## 4. Terminal and Commands

The terminal is one of the project's main components.

Its graphical interface features a customised prompt, organised output, command history and operation execution.

In addition to simulated traditional commands, the terminal now integrates Py-Nmap, allowing real TCP port analysis operations.

### Navigation and File Management

| Command | Description |
|---|---|
| `help` | Displays available commands. |
| `pwd` | Displays the current path. |
| `ls` | Lists files and directories. |
| `ls -la` | Displays hidden files and detailed information. |
| `cd <directory>` | Enters a directory. |
| `cd ..` | Returns to the previous directory. |
| `cd ~` | Returns to the home directory. |
| `mkdir <name>` | Creates a directory. |
| `touch <file>` | Creates an empty file. |
| `cat <file>` | Displays file contents. |
| `echo <text> > <file>` | Writes content to a file. |
| `rm <name>` | Removes a file or directory. |

### System and Customisation

| Command | Description |
|---|---|
| `whoami` | Displays the current username. |
| `uname` | Displays the simulated system name. |
| `uname -a` | Displays fictional system and kernel information. |
| `uptime` | Displays session uptime. |
| `neofetch` | Displays system information with a visual representation. |
| `fastfetch` | Displays simulated system information. |
| `fetch` | Displays information about the simulated environment. |
| `passwd` | Allows the session password to be changed. |
| `sudo` | Displays a simulated authorisation response. |
| `theme <colour>` | Changes the terminal colour. |
| `history` | Displays the command history. |
| `clear` | Clears the terminal display. |
| `date` | Displays the date and time. |
| `exit` | Exits the terminal. |

**Available colours:** `ciano`, `verde`, `magenta`, `azul` and `amarelo`.

### Network and Py-Nmap

| Command | Description |
|---|---|
| `ifconfig` | Displays simulated network information. |
| `ip` | Displays simulated network information. |
| `ping <host>` | Displays simulated connectivity responses. |
| `nmap <target>` | Performs a TCP scan using Py-Nmap. |
| `matrix` | Starts a terminal character animation. |
| `calc` | Opens the calculator. |
| `jogos` | Opens the games platform. |

**Important:** `ifconfig`, `ip` and `ping` are simulated commands. The `nmap` command, however, uses the Py-Nmap module to perform real TCP communication and scans.

## 5. Py-Nmap Integration

One of Linux Simulator's major technical updates was the integration of Py-Nmap directly into the graphical terminal.

Previously, network tools displayed simulated information. With the new implementation, the terminal can perform real TCP scans.

The module was developed in Python and integrated into the command interpreter.

### Implemented Features

- TCP Connect Scan.
- Open port identification.
- Closed port identification.
- Filtered port identification.
- Association of ports with known services.
- Banner and version detection when available.
- Host status identification.
- Latency display.
- Scan intensity configuration.
- Concurrent execution using threads.

### Usage Example

```bash
nmap 127.0.0.1 -p 22,80,8080 -T4
```

The terminal presents an organised report containing information about the target, detected ports, services, latency and available versions.

**Security:** only scan equipment you own, controlled laboratories or networks for which you have explicit authorisation. Scans involve real communication with the targets.

## 6. Additional Applications

In addition to the terminal, Linux Simulator provides different applications integrated into its graphical environment.

### 🌍 Browser

A graphical application with internal pages accessible through its address bar.

Currently includes:

- Home page.
- Calculator.
- Games platform.

Internal addresses use the `navegador://` format.

### 🧮 Calculator

Implements basic mathematical operations:

- Addition.
- Subtraction.
- Multiplication.
- Division.

### 🎮 Games Platform

The environment includes five games:

1. Number guessing game.
2. Heads or tails.
3. Questions and answers.
4. Hangman.
5. Simulated Russian roulette.

Russian roulette is exclusively a text-based simulation.

### 📅 Calendar

Allows users to select a month and year to view its layout.

### 🌎 International Clock

The environment provides time displays for different regions:

| City / Region | Country |
|---|---|
| Brasília | 🇧🇷 Brazil |
| Beijing | 🇨🇳 China |
| Moscow | 🇷🇺 Russia |
| Paris | 🇫🇷 France |
| Washington | 🇺🇸 United States |

### 📂 Folder Manager

Allows navigation through the virtual file and download directories provided by the simulator.

## 7. Virtual File System

The simulator includes its own file system, implemented using Python data structures.

The environment allows users to:

- Create directories.
- Create files.
- Navigate between folders.
- List files and directories.
- Read file contents.
- Write information to files.
- Remove files and directories.
- Display hidden files.

Files and directories are stored in data structures while the programme is running.

Therefore, these operations do not modify the computer's actual file system.

## 8. Architecture and Code Organisation

The project has undergone a structural reorganisation to separate the responsibilities of each component.

The architecture uses independent modules for applications, games and core components.

With the implementation of the graphical interface, the project also gained components responsible for visual presentation and application management.

### Project Structure

```text
Simulador-Linux/
│
├── assets/
│   ├── 1000107790.png
│   ├── 1000107789.png
│   └── 1000107787.png
│
├── Projetos_python/
│   │
│   ├── aplicativos/
│   │   ├── calculadora.py
│   │   ├── calendario.py
│   │   ├── navegador.py
│   │   ├── pastas.py
│   │   ├── relogio.py
│   │   └── terminal.py
│   │
│   ├── jogos/
│   │   ├── adivinhacao.py
│   │   ├── cara_ou_coroa.py
│   │   ├── forca.py
│   │   ├── pergunta_resposta.py
│   │   ├── plataforma.py
│   │   └── roleta_russa.py
│   │
│   ├── nucleo/
│   │   ├── cores.py
│   │   ├── gerador_senha.py
│   │   ├── sistema_arquivos.py
│   │   └── sistema_operacional.py
│   │
│   └── main.py
│
├── Reports/
│   ├── imagens/
│   ├── Relatorio-Simulador-Linux-PT-BR.md
│   └── Report-Simulador-Linux-EN-UK.md
│
└── README.md
```

*Note: this tree presents the documented module organisation and may not include every internal file in the current version.*

### Module Responsibilities

| Directory / File | Responsibility |
|---|---|
| `aplicativos/` | Groups the environment's applications. |
| `terminal.py` | Manages the terminal and its commands. |
| `calculadora.py` | Implements the calculator. |
| `calendario.py` | Implements the calendar. |
| `navegador.py` | Implements the browser. |
| `pastas.py` | Manages navigation through virtual folders. |
| `relogio.py` | Implements the clock. |
| `jogos/` | Groups the available games. |
| `plataforma.py` | Manages access to the games. |
| `nucleo/` | Contains the core components. |
| `cores.py` | Defines colour codes. |
| `gerador_senha.py` | Generates and validates passwords. |
| `sistema_arquivos.py` | Implements the virtual file system. |
| `sistema_operacional.py` | Manages the main environment and its components. |

## 9. Technologies and Concepts

| Technology / Concept | Application |
|---|---|
| Python 3 | Main programming language. |
| Tkinter | Graphical interface development. |
| Object-Oriented Programming | Feature organisation. |
| Modularisation | Separation of code into modules. |
| Threading | Concurrent operation execution. |
| Socket | TCP communication and port analysis. |
| DNS | Name resolution. |
| `secrets` | Password generation. |
| `random` | Game mechanics. |
| `calendar` | Calendar generation. |
| `datetime` | Date and time handling. |
| `zoneinfo` | Time-zone management. |
| `time` | Timing intervals. |
| `json` | Data organisation. |
| `csv` | Tabular data handling. |
| CLI | Command-line interface. |
| GUI | Graphical user interface. |

## 10. How to Run

### Requirements

- Python 3.9 or later.
- Tkinter available in the Python installation.
- A terminal capable of running Python applications.

On Debian- and Ubuntu-based distributions, if Tkinter is unavailable:

```bash
sudo apt install python3-tk
```

### Clone the Repository

```bash
git clone https://github.com/Udinocraft/Simulador-Linux.git
```

### Enter the Project Directory

```bash
cd Simulador-Linux/Projetos_python
```

### Run

```bash
python3 main.py
```

When launched, the programme displays the authentication screen and generates a session access password.

The password is also displayed in the terminal used to start the application.

## 11. Reports and Documentation

The repository provides technical reports in Portuguese and English, documenting the development process and technologies used.

### 🇧🇷 Portuguese

[📄 Linux Simulator Report - PT-BR](Reports/Relatorio-Simulador-Linux-PT-BR.md)

### 🇬🇧 English

[📄 Linux Simulator Report - EN-GB](Reports/Report-Simulador-Linux-EN-UK.md)

## 12. Simulation Limitations

Linux Simulator is an educational environment developed in Python. Although it recreates elements of a Linux desktop, it has several limitations:

- It is not a real operating system.
- It does not use the Linux kernel for booting.
- It does not have its own bootloader.
- It does not execute a native Linux shell.
- Its virtual file system does not replace the actual file system.
- Some hardware and kernel information is fictional.
- Some network tools are simulated.
- Py-Nmap performs real TCP scans.
- The graphical interface depends on Tkinter.

These limitations are part of the project's educational purpose.

## 13. Future Objectives

The project has potential to expand beyond a Python-based educational environment.

Possible future developments include:

- Expanding the architecture using C, Bash and Python.
- Developing additional applications.
- Improving file management.
- Integrating additional cybersecurity tools.
- Developing system administration features.
- Researching the Linux kernel and operating system architecture.
- Research and development of an independent Linux distribution.

The possibility of developing an independent distribution based on the Linux kernel represents a future research and development direction, not an already implemented feature.

## 14. Educational Purpose

Linux Simulator brings together knowledge of software development, graphical interfaces, operating systems, networking and cybersecurity.

Its development provides practical experience in designing, implementing and integrating different components of a computing environment.

More than a terminal simulation, the project aims to evolve into an increasingly complete, modular and extensible environment.

---

**Project:** Linux Simulator  
**Repository:** [github.com/Udinocraft/Simulador-Linux](https://github.com/Udinocraft/Simulador-Linux)  
**Author:** Udinocraft  
**Language:** Python 3  
**Purpose:** Educational Linux-inspired environment
