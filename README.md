# 🐧 Linux Simulator

**A Linux-Inspired Operating Environment Simulated with Python**

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Project](https://img.shields.io/badge/Project-Linux%20Simulator-2563eb?style=for-the-badge)](https://github.com/Udinocraft/Simulador-Linux)
[![Interface](https://img.shields.io/badge/Interface-CLI-111827?style=for-the-badge)](https://github.com/Udinocraft/Simulador-Linux)
[![Languages](https://img.shields.io/badge/Languages-PT--BR%20%7C%20EN--UK-16a34a?style=for-the-badge)](#-languages)

---

# 🇧🇷 Português

## 1. Sobre o Projeto

O **Linux Simulator** é um projeto desenvolvido em Python que reproduz, de maneira interativa e educacional, elementos de um ambiente operacional inspirado no Linux.

A aplicação oferece uma interface de linha de comando (CLI), na qual o usuário pode interagir com um sistema virtual, executar comandos, navegar por diretórios, manipular arquivos e utilizar diferentes ferramentas e funcionalidades.

O ambiente também disponibiliza aplicações complementares, como navegador, calculadora, calendário, relógio, gerenciador de pastas e uma plataforma de jogos.

O desenvolvimento tem como objetivo aplicar e aprofundar conhecimentos de Python, Programação Orientada a Objetos (POO), estruturas de dados, lógica de programação, tratamento de exceções e organização modular de código.

O projeto passou por uma reorganização estrutural, separando suas funcionalidades em diferentes módulos e diretórios, tornando o código mais organizado, compreensível e preparado para futuras atualizações.

## 2. Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| 🔐 Autenticação | Sistema de login com validação de senha e limite de tentativas. |
| 💻 Terminal interativo | Interface CLI com comandos inspirados no Linux. |
| 📁 Sistema de arquivos | Criação, navegação, leitura e remoção de arquivos e diretórios virtuais. |
| 🎨 Personalização | Alteração das cores do terminal. |
| 📜 Histórico | Registro dos comandos executados durante a sessão. |
| 🌐 Ferramentas de rede | Simulações de interfaces, conectividade e varredura de portas. |
| 🖥️ Informações do sistema | Exibição de informações fictícias do sistema e kernel. |
| 🔑 Gerador de senhas | Geração e validação de senhas utilizando o módulo `secrets`. |
| 🧮 Calculadora | Operações matemáticas básicas. |
| 🌍 Navegador | Aplicação de navegação simulada. |
| 🎮 Plataforma de jogos | Jogos interativos acessíveis pelo ambiente. |
| 📅 Calendário | Exibição de calendários por mês e ano. |
| 🕐 Relógio | Exibição contínua do horário. |
| 📂 Gerenciador de pastas | Navegação por áreas virtuais de arquivos e downloads. |
| 🟢 Efeito Matrix | Animação textual executada no terminal. |

## 3. Terminal e comandos

O terminal é um dos principais componentes do projeto. Ele oferece uma experiência inspirada em distribuições Linux, com prompt personalizado, navegação por diretórios, histórico de comandos e ferramentas simuladas.

### Navegação e gerenciamento de arquivos

| Comando | Descrição |
|---|---|
| `help` | Exibe a lista de comandos disponíveis. |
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

### Rede e ferramentas

| Comando | Descrição |
|---|---|
| `ifconfig` | Exibe interfaces e configurações de rede fictícias. |
| `ip` | Exibe informações de rede simuladas. |
| `ping <host>` | Apresenta respostas de conectividade simuladas. |
| `nmap <alvo>` | Apresenta uma simulação de varredura de portas. |
| `matrix` | Inicia uma animação de caracteres no terminal. |
| `calc` | Abre a calculadora. |
| `jogos` | Abre a plataforma de jogos. |

**Importante:** os comandos de rede não realizam comunicação com hosts reais. As respostas de `ping`, `nmap`, `ifconfig` e `ip` são dados fictícios utilizados para representar visualmente o funcionamento dessas ferramentas.

O terminal também não executa comandos nativos do Linux ou comandos do sistema operacional hospedeiro.

## 4. Sistema de arquivos virtual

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
- Consultar informações básicas de permissões simuladas.

Os arquivos e diretórios são armazenados em estruturas de dados na memória durante a execução do programa.

Portanto, as alterações não representam modificações no sistema de arquivos real do computador.

## 5. Aplicações e ferramentas complementares

Além do terminal, o Linux Simulator disponibiliza diferentes aplicações acessíveis pelo ambiente principal.

### 🔑 Gerador de senhas

Utiliza o módulo `secrets` para gerar senhas aleatórias e verificar critérios de segurança implementados no projeto.

A validação considera:

- Letras maiúsculas.
- Letras minúsculas.
- Números.
- Caracteres especiais.
- Comprimento mínimo definido pelo programa.

### 🧮 Calculadora

Implementa operações matemáticas básicas:

- Adição.
- Subtração.
- Multiplicação.
- Divisão.

Também possui validação de entradas e tratamento de divisão por zero.

### 🌍 Navegador

Aplicação complementar integrada ao ambiente, simulando uma funcionalidade de navegação.

### 🎮 Plataforma de jogos

O ambiente inclui cinco jogos:

1. Jogo de adivinhação.
2. Cara ou coroa.
3. Perguntas e respostas.
4. Jogo da forca.
5. Roleta russa simulada.

Os jogos utilizam estruturas condicionais, repetição, listas, dicionários e geração de números aleatórios.

A roleta russa é exclusivamente uma simulação textual, sem qualquer interação com armas ou objetos reais.

### 📅 Calendário

Permite selecionar um mês e um ano para visualizar sua organização.

### 🕐 Relógio

Apresenta continuamente a data e o horário.

### 📂 Gerenciador de pastas

Permite navegar pelas áreas virtuais de arquivos e downloads disponibilizadas pelo simulador.

## 6. Arquitetura e organização do código

Uma das atualizações estruturais do projeto foi a reorganização do código em módulos separados.

Anteriormente, diferentes funcionalidades estavam concentradas em uma estrutura menos modular. A nova organização divide o projeto em três diretórios principais:

- `aplicativos/`: reúne as aplicações disponíveis no ambiente.
- `jogos/`: concentra os jogos da plataforma.
- `nucleo/`: contém os componentes responsáveis pelo funcionamento central do simulador.

O arquivo `main.py` funciona como ponto de entrada da aplicação.

### Estrutura atual

```text
Simulador-Linux/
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
│   ├── Relatorio_Simulador_Linux_PT-BR.pdf
│   └── Report_Simulador_Linux_EN-GB.pdf
│
└── README.md
```

### Responsabilidade dos módulos

| Diretório / Arquivo | Responsabilidade |
|---|---|
| `main.py` | Inicializa a aplicação e inicia o processo de autenticação. |
| `aplicativos/` | Agrupa as aplicações e ferramentas do ambiente. |
| `terminal.py` | Gerencia o terminal e seus comandos. |
| `calculadora.py` | Implementa a calculadora. |
| `calendario.py` | Implementa o calendário. |
| `navegador.py` | Implementa o navegador simulado. |
| `pastas.py` | Gerencia a navegação pelas pastas virtuais. |
| `relogio.py` | Implementa o relógio. |
| `jogos/` | Agrupa os jogos disponíveis. |
| `plataforma.py` | Gerencia o acesso aos jogos. |
| `nucleo/` | Reúne os componentes centrais do simulador. |
| `cores.py` | Define os códigos de cores da interface. |
| `gerador_senha.py` | Gera e valida senhas. |
| `sistema_arquivos.py` | Implementa o sistema de arquivos virtual. |
| `sistema_operacional.py` | Controla o ambiente principal, autenticação, sessão e aplicações. |

Essa arquitetura permite separar responsabilidades, facilitar a manutenção e tornar futuras expansões mais organizadas.

## 7. Tecnologias e conceitos utilizados

| Tecnologia / Conceito | Aplicação no projeto |
|---|---|
| Python 3 | Linguagem principal. |
| Programação Orientada a Objetos | Organização das funcionalidades em classes. |
| Modularização | Separação do código em diferentes módulos e diretórios. |
| Funções e métodos | Separação das operações e responsabilidades. |
| Estruturas condicionais | Controle de menus, validações e decisões. |
| Estruturas de repetição | Execução contínua do terminal e aplicações. |
| Listas e dicionários | Armazenamento e organização de dados. |
| Tratamento de exceções | Gerenciamento de entradas inválidas e interrupções. |
| `secrets` | Geração de senhas. |
| `random` | Mecânicas e resultados dos jogos. |
| `calendar` | Geração de calendários. |
| `datetime` | Manipulação de data e horário. |
| `zoneinfo` | Manipulação de fusos horários. |
| `time` | Controle de intervalos e efeitos visuais. |
| CLI | Interface de interação com o usuário. |

## 8. Como executar

### Requisitos

- Python 3.9 ou superior.
- Terminal compatível com a execução de aplicações Python.

O projeto utiliza módulos da biblioteca padrão do Python, não exigindo a instalação de dependências externas.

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
python main.py
```

Em algumas distribuições, pode ser necessário utilizar:

```bash
python3 main.py
```

Após iniciar, o programa gera uma senha de acesso para a sessão e apresenta a tela de autenticação.

## 9. Relatórios e documentação

O repositório disponibiliza relatórios técnicos em português e inglês, documentando o desenvolvimento do projeto e as tecnologias utilizadas.

### 🇧🇷 Português

[📄 Relatório do Simulador Linux - PT-BR](Reports/Relatorio_Simulador_Linux_PT-BR.pdf)

### 🇬🇧 English

[📄 Linux Simulator Report - EN-GB](Reports/Report_Simulador_Linux_EN-GB.pdf)

Os documentos apresentam o processo de desenvolvimento, as funcionalidades implementadas, as tecnologias utilizadas e os conhecimentos aplicados.

## 10. Aprendizados e conhecimentos aplicados

O desenvolvimento e a atualização do Linux Simulator proporcionaram experiência prática em diferentes áreas da programação:

- Desenvolvimento de aplicações em Python.
- Programação Orientada a Objetos.
- Modularização e organização de código.
- Separação de responsabilidades.
- Construção de interfaces CLI.
- Manipulação de estruturas de dados.
- Implementação de sistemas virtuais.
- Criação de comandos personalizados.
- Validação de entradas.
- Tratamento de exceções.
- Geração de dados aleatórios.
- Utilização de módulos da biblioteca padrão.
- Simulação de ferramentas e conceitos do ambiente Linux.
- Revisão e aprimoramento de código existente.
- Documentação técnica.

## 11. Limitações da simulação

O Linux Simulator é um ambiente educacional desenvolvido em Python. Apesar de utilizar comandos e elementos inspirados no Linux, existem limitações importantes:

- Não é um sistema operacional real.
- Não executa um shell Linux nativo.
- Não executa comandos diretamente no sistema hospedeiro.
- O sistema de arquivos é virtual e mantido em memória.
- As informações de hardware, kernel e sistema são fictícias.
- As ferramentas de rede apresentam resultados simulados.
- As funcionalidades não substituem ferramentas reais de administração de sistemas ou análise de redes.

Essas limitações fazem parte da proposta do projeto: reproduzir conceitos de maneira controlada, interativa e didática.

## 12. Objetivo educacional

O Linux Simulator foi desenvolvido com foco no aprendizado de Python, na aplicação de Programação Orientada a Objetos e na compreensão de conceitos relacionados ao ecossistema Linux.

O projeto reúne programação, lógica, estruturas de dados, modularização e conceitos básicos de sistemas operacionais em uma única aplicação.

Mais do que reproduzir comandos, sua proposta é demonstrar como diferentes funcionalidades podem ser construídas, organizadas e integradas utilizando Python.

---

# 🇬🇧 English (UK)

## 1. About the Project

**Linux Simulator** is a Python project that provides an interactive and educational representation of a Linux-inspired operating environment.

The application features a Command-Line Interface (CLI), allowing users to interact with a virtual system, execute commands, navigate directories, manage files and access different tools and features.

The environment also includes additional applications such as a browser, calculator, calendar, clock, folder manager and games platform.

The project was developed to apply and improve knowledge of Python, Object-Oriented Programming (OOP), data structures, programming logic, exception handling and modular code organisation.

The project has also undergone a structural reorganisation, separating its features into different modules and directories, making the code easier to maintain, understand and expand.

## 2. Features

| Feature | Description |
|---|---|
| 🔐 Authentication | Login system with password validation and limited attempts. |
| 💻 Interactive terminal | CLI featuring Linux-inspired commands. |
| 📁 File system | Creation, navigation, reading and removal of virtual files and directories. |
| 🎨 Customisation | Terminal colour customisation. |
| 📜 Command history | Records commands executed during the session. |
| 🌐 Network tools | Simulated network interfaces, connectivity and port scanning information. |
| 🖥️ System information | Displays fictional system and kernel information. |
| 🔑 Password generator | Password generation and validation using Python's `secrets` module. |
| 🧮 Calculator | Basic mathematical operations. |
| 🌍 Browser | Simulated browsing application. |
| 🎮 Games platform | Interactive games accessible through the environment. |
| 📅 Calendar | Displays calendars by month and year. |
| 🕐 Clock | Continuously displays the time. |
| 📂 Folder manager | Navigation through virtual file and download directories. |
| 🟢 Matrix effect | Text-based terminal animation. |

## 3. Terminal and Commands

The terminal is one of the project's main components. It provides an experience inspired by Linux distributions, featuring a customised prompt, directory navigation, command history and simulated tools.

### Navigation and File Management

| Command | Description |
|---|---|
| `help` | Displays the available commands. |
| `pwd` | Displays the current path. |
| `ls` | Lists files and directories. |
| `ls -la` | Displays hidden files and detailed information. |
| `cd <directory>` | Enters a directory. |
| `cd ..` | Returns to the previous directory. |
| `cd ~` | Returns to the home directory. |
| `mkdir <name>` | Creates a directory. |
| `touch <file>` | Creates an empty file. |
| `cat <file>` | Displays a file's contents. |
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
| `clear` | Visually clears the terminal. |
| `date` | Displays the current date and time. |
| `exit` | Exits the terminal. |

**Available colours:** `ciano`, `verde`, `magenta`, `azul` and `amarelo`.

### Network and Tools

| Command | Description |
|---|---|
| `ifconfig` | Displays fictional network interfaces and configuration. |
| `ip` | Displays simulated network information. |
| `ping <host>` | Displays simulated connectivity responses. |
| `nmap <target>` | Displays a simulated port scan. |
| `matrix` | Starts a terminal character animation. |
| `calc` | Opens the calculator. |
| `jogos` | Opens the games platform. |

**Important:** network commands do not communicate with real hosts. Responses from `ping`, `nmap`, `ifconfig` and `ip` are fictional data used to visually represent how these tools work.

The terminal does not execute native Linux commands or commands on the host operating system.

## 4. Virtual File System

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
- View basic simulated permission information.

Files and directories are stored in data structures in memory while the programme is running.

Therefore, these operations do not modify the computer's actual file system.

## 5. Additional Applications and Tools

In addition to the terminal, Linux Simulator provides different applications accessible through the main environment.

### 🔑 Password Generator

Uses Python's `secrets` module to generate random passwords and validate implemented security criteria.

### 🧮 Calculator

Implements basic mathematical operations:

- Addition.
- Subtraction.
- Multiplication.
- Division.

It also includes input validation and division-by-zero handling.

### 🌍 Browser

A complementary application integrated into the environment, simulating browsing functionality.

### 🎮 Games Platform

The environment includes five games:

1. Number guessing game.
2. Heads or tails.
3. Questions and answers.
4. Hangman.
5. Simulated Russian roulette.

The games use conditional statements, loops, lists, dictionaries and random number generation.

Russian roulette is exclusively a text-based simulation, with no interaction with real weapons or objects.

### 📅 Calendar

Allows users to select a month and year to display its layout.

### 🕐 Clock

Continuously displays the date and time.

### 📂 Folder Manager

Allows navigation through the virtual file and download directories provided by the simulator.

## 6. Architecture and Code Organisation

One of the project's structural updates was the reorganisation of the code into separate modules.

Previously, different features were concentrated in a less modular structure. The new organisation divides the project into three main directories:

- `aplicativos/`: contains the applications available in the environment.
- `jogos/`: contains the games platform and its games.
- `nucleo/`: contains the core components responsible for the simulator's operation.

The `main.py` file serves as the application's entry point.

### Current Structure

```text
Simulador-Linux/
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
│   ├── Relatorio_Simulador_Linux_PT-BR.pdf
│   └── Report_Simulador_Linux_EN-GB.pdf
│
└── README.md
```

### Module Responsibilities

| Directory / File | Responsibility |
|---|---|
| `main.py` | Initialises the application and starts authentication. |
| `aplicativos/` | Groups the environment's applications and tools. |
| `terminal.py` | Manages the terminal and its commands. |
| `calculadora.py` | Implements the calculator. |
| `calendario.py` | Implements the calendar. |
| `navegador.py` | Implements the simulated browser. |
| `pastas.py` | Manages navigation through virtual folders. |
| `relogio.py` | Implements the clock. |
| `jogos/` | Groups the available games. |
| `plataforma.py` | Manages access to the games. |
| `nucleo/` | Contains the simulator's core components. |
| `cores.py` | Defines the interface colour codes. |
| `gerador_senha.py` | Generates and validates passwords. |
| `sistema_arquivos.py` | Implements the virtual file system. |
| `sistema_operacional.py` | Controls the main environment, authentication, session and applications. |

This architecture separates responsibilities, simplifies maintenance and provides a more organised foundation for future development.

## 7. Technologies and Concepts

| Technology / Concept | Application |
|---|---|
| Python 3 | Main programming language. |
| Object-Oriented Programming | Organisation of features into classes. |
| Modularisation | Separation of code into different modules and directories. |
| Functions and methods | Separation of operations and responsibilities. |
| Conditional statements | Menus, validation and decision-making. |
| Loops | Continuous execution of the terminal and applications. |
| Lists and dictionaries | Data storage and organisation. |
| Exception handling | Management of invalid inputs and interruptions. |
| `secrets` | Password generation. |
| `random` | Game mechanics and outcomes. |
| `calendar` | Calendar generation. |
| `datetime` | Date and time handling. |
| `zoneinfo` | Time zone handling. |
| `time` | Timing intervals and visual effects. |
| CLI | User interaction interface. |

## 8. How to Run

### Requirements

- Python 3.9 or later.
- A terminal capable of running Python applications.

The project uses Python standard library modules and does not require external dependencies.

### Clone the Repository

```bash
git clone https://github.com/Udinocraft/Simulador-Linux.git
```

### Enter the Project Directory

```bash
cd Simulador-Linux/Projetos_python
```

### Run the Programme

```bash
python main.py
```

On some distributions, you may need to use:

```bash
python3 main.py
```

After starting, the programme generates a session password and displays the authentication screen.

## 9. Reports and Documentation

The repository provides technical reports in Brazilian Portuguese and English, documenting the development process and technologies used.

### 🇧🇷 Portuguese

[📄 Linux Simulator Report - PT-BR](Reports/Relatorio_Simulador_Linux_PT-BR.pdf)

### 🇬🇧 English

[📄 Linux Simulator Report - EN-GB](Reports/Report_Simulador_Linux_EN-GB.pdf)

The documents cover the development process, implemented features, technologies and applied knowledge.

## 10. Learning Outcomes

The development and revision of Linux Simulator provided practical experience in several programming areas:

- Python application development.
- Object-Oriented Programming.
- Modular code organisation.
- Separation of responsibilities.
- CLI development.
- Data structure manipulation.
- Virtual system implementation.
- Custom command development.
- Input validation.
- Exception handling.
- Random data generation.
- Python standard library usage.
- Simulation of Linux environment tools and concepts.
- Code review and improvement.
- Technical documentation.

## 11. Simulation Limitations

Linux Simulator is an educational environment developed in Python. Although it uses commands and elements inspired by Linux, it has several limitations:

- It is not a real operating system.
- It does not execute a native Linux shell.
- It does not run commands directly on the host operating system.
- Its file system is virtual and stored in memory.
- Hardware, kernel and system information is fictional.
- Network tools display simulated results.
- Its features do not replace real system administration or network analysis tools.

These limitations are part of the project's purpose: to represent concepts in a controlled, interactive and educational way.

## 12. Educational Purpose

Linux Simulator was developed to support Python programming education, the practical application of Object-Oriented Programming and the understanding of concepts related to the Linux ecosystem.

The project brings together programming, logic, data structures, modularisation and basic operating system concepts in a single application.

Its purpose goes beyond reproducing commands: it demonstrates how different features can be developed, organised and integrated using Python.

---

**Project:** Linux Simulator  
**Repository:** [github.com/Udinocraft/Simulador-Linux](https://github.com/Udinocraft/Simulador-Linux)  
**Author:** CyberMota  
**Language:** Python 3  
**Purpose:** Educational Linux-inspired environment simulation
