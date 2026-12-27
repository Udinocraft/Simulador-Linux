<div align="center">

# Simulador-Linux

author: CyberMota

</div>

---

## Contents

- [Chapter 1 – What is it?](#chapter-1--what-is-it)
  - [1.1 Overview](#11-overview)
  - [1.2 Features of the simulator](#12-features-of-the-simulator)
  - [1.3 Distributions that inspired the project](#13-distributions-that-inspired-the-project)
  - [1.4 Project structure](#14-project-structure)
  - [1.5 Limitations](#15-limitations)
- [Chapter 2 – Simulador-Linux vs Real Linux](#chapter-2--simulador-linux-vs-real-linux)
  - [2.1 What Linux really is](#21-what-linux-really-is)
  - [2.2 Main differences](#22-main-differences)
  - [2.3 Why it is still a simulator](#23-why-it-is-still-a-simulator)
  - [2.4 The history of Linux](#24-the-history-of-linux)
  - [2.5 Tux, the mascot](#25-tux-the-mascot)
- [Chapter 3 – AI](#chapter-3--ai)
  - [3.1 Claude AI – writing the code structure](#31-claude-ai--writing-the-code-structure)
  - [3.2 ChatGPT – organising GitHub and the README](#32-chatgpt--organising-github-and-the-readme)
  - [3.3 Gemini – research and up-to-date sources](#33-gemini--research-and-up-to-date-sources)
  - [3.4 Workflow](#34-workflow)
  - [3.5 Human review is still necessary](#35-human-review-is-still-necessary)
- [Chapter 4 – IDE](#chapter-4--ide)
  - [4.1 PyCharm](#41-pycharm)
  - [4.2 Advantages for this project](#42-advantages-for-this-project)
- [Chapter 5 – V1.0 vs V2.0](#chapter-5--v10-vs-v20)
  - [5.1 General comparison](#51-general-comparison)
  - [5.2 The look of V2.0](#52-the-look-of-v20)
  - [5.3 Py-Nmap integration](#53-py-nmap-integration)
  - [5.4 Removal of the print command](#54-removal-of-the-print-command)
  - [5.5 Count of lines with print](#55-count-of-lines-with-print)
- [Chapter 6 – Update: languages, bank and Snake](#chapter-6--update-languages-bank-and-snake)
  - [6.1 New time zones](#61-new-time-zones)
  - [6.2 Settings and languages](#62-settings-and-languages)
  - [6.3 Bank and currencies](#63-bank-and-currencies)
  - [6.4 Snake and the skin shop](#64-snake-and-the-skin-shop)
  - [6.5 What changed in the code](#65-what-changed-in-the-code)

---

## Chapter 1 – What is it?

### 1.1 Overview

**Simulador-Linux** is a program written in Python that reproduces, inside a window, the experience of using a Linux system. When it is run, the user goes through a lock screen with a password, reaches a desktop and can open applications such as a terminal, a browser, a folder manager, a calendar and games, all working inside a single program started by the file `main.py`.

It is a personal study project. It brings together, in one place, programming logic, object-oriented programming, graphical interfaces with Tkinter, concurrency (threads), networking (sockets) and the organisation of code into packages. It needs no external libraries: it uses only Python's standard library. The interface starts in Portuguese, as most figures in this report show, and can be switched to six other languages.

<p align="center">
  <img src="imagens/figura-01-tela-de-bloqueio.png" alt="Figure 1 – Lock screen" width="85%">
</p>
<p align="center"><em>Figure 1 – Lock screen: white password field with rounded corners and, just below it, the generated password (example password).</em></p>

### 1.2 Features of the simulator

| Module | What it does |
|---|---|
| **Lock screen** | Automatically generates a secure 12-character password (upper case, lower case, digits and symbols, using the `secrets` module). There are 5 attempts; on the fifth wrong attempt the screen turns red and the program closes by itself. |
| **Desktop** | Red and black gradient wallpaper, a clock centred at the top (click it to change the time zone: Brasília, Paris, Beijing, Tokyo, Moscow, Washington, Berlin or London), a settings gear and access icons on the right-hand side. |
| **Terminal** | Interpreter with 36 commands: files (ls, cd, mkdir, touch, cat, echo, rm), system (neofetch, uname, uptime, whoami, history, theme, passwd) and networking (nmap, ping, dns, service, target, results, export, config, pynmap). |
| **Folders** | Graphical manager that browses the same virtual file system as the terminal: whatever is created with `mkdir` or `touch` appears in the window. |
| **Browser** | Built-in browser with three pages: a calculator (+, −, ×, ÷, with division by zero blocked), a bank and the games platform. |
| **Calendar** | Monthly calendar with month and year selection, navigation buttons and the current day highlighted. |
| **Settings** | Choice of seven languages, which also set the currency and the bank account. |
| **Games** | Guess the number, heads or tails, question and answer, hangman, Russian roulette and Snake. |

<p align="center">
  <img src="imagens/figura-02-area-de-trabalho.png" alt="Figure 2 – Desktop" width="85%">
</p>
<p align="center"><em>Figure 2 – Desktop: clock at the top, lock button, settings gear and icons for Folders, Browser, Terminal and Calendar.</em></p>

### 1.3 Distributions that inspired the project

The simulator does not copy any one distribution, but it borrows ideas from three of them, each contributing part of the project's identity:

| Distribution | Origin | What it inspired in the simulator |
|---|---|---|
| **Arch Linux** | Created by Judd Vinet; first release in 2002. A minimalist distribution with continuous updates (rolling release) and the pacman package manager. | The `neofetch` command shows an "Arch Linux" system with a kernel in the style of `6.11.6-arch1-1` and a pacman package count. The spirit of the project also comes from Arch: the terminal is the heart of the system. |
| **Kali Linux** | Released in 2013 by Offensive Security (now OffSec) as the successor to BackTrack. Based on Debian and aimed at security and network testing. | The two-line prompt in the format `┌──(user㉿host)-[folder]`, and the focus on network tools, with the Py-Nmap integration. |
| **Ubuntu** | Released in 2004 by Canonical, founded by Mark Shuttleworth. Based on Debian and known for being easy to use. | The idea of a friendly desktop where the browser, files, calendar and clock are one click away, designed for people who are just starting out. |

### 1.4 Project structure

The code is divided into four packages, each with its own responsibility, plus the entry point `main.py`:

```text
Simulador-Linux/
├── main.py                    entry point
├── nucleo/                    system rules
│   ├── cores.py               ANSI terminal colours
│   ├── gerador_senha.py       secure password generation
│   ├── sistema_arquivos.py    virtual file system (in memory)
│   ├── sistema_operacional.py session, screens and windows
│   ├── idiomas.py   traducoes.py   banco.py
│   └── pynmap.py              Py-Nmap network engine
├── interface/                 appearance (Tkinter)
│   ├── tema.py   icones.py   janela.py
│   ├── tela_login.py          lock screen
│   └── area_trabalho.py       wallpaper, clock and icons
├── aplicativos/               system programs
│   ├── comandos.py            command interpreter
│   ├── terminal.py   navegador.py   calculadora.py
│   ├── calendario.py   pastas.py   relogio.py
│   └── configuracoes.py   banco.py
└── jogos/                     platform and the 6 games
```

The entry file is short: it generates the password, creates the main window and hands control over to the system.

<p align="center">
  <img src="imagens/figura-03-main-py.png" alt="Figure 3 – The main.py file" width="70%">
</p>
<p align="center"><em>Figure 3 – The main.py file, the entry point of the project.</em></p>

### 1.5 Limitations

Because it is a simulation written in Python, the project has limits that are important to make clear:

- **In-memory file system:** everything created in the terminal or in the folders is lost when the program is closed. The same applies to the bank balance, skins, best score and language.
- **Terminal in Portuguese only:** switching language does not translate the terminal's commands or responses.
- **Imitated commands:** each command is a Python function that reproduces the expected result. There are no real processes, permissions or installed packages. `sudo`, for example, always denies access.
- **Fictitious system information:** data such as CPU, memory and kernel shown by `neofetch` are fixed values, not readings from the machine.
- **Reduced set of commands:** there are 36 commands, with no pipes (`|`), no redirection other than `echo > file`, and no scripts.
- **Partly real networking:** `nmap`, `ping` and `dns` use real sockets, but it is a simple TCP scan (no SYN scanning, operating-system detection or scripts from the original Nmap) and it depends on the network and the system where the program runs.
- **Responsible use:** port scans should only be run on your own equipment or with permission.
- **A single user and a single session,** with no real multitasking between applications.

---

## Chapter 2 – Simulador-Linux vs Real Linux

### 2.1 What Linux really is

Strictly speaking, **Linux is a kernel**, the core of an operating system. It is the part that talks directly to the hardware and provides programs with the basic services: managing processes and memory, controlling devices through drivers, organising files on disks, looking after the network and enforcing security permissions. What we call "a Linux" in everyday speech is a **distribution**: the kernel plus tools (many of them from the GNU project), a package manager, a graphical environment and applications. Arch, Kali and Ubuntu are examples of distributions.

### 2.2 Main differences

| Aspect | Real Linux | Simulador-Linux |
|---|---|---|
| **Core** | The Linux kernel, written mainly in C, running with full access to the hardware. | There is no kernel. The program is run by the Python interpreter, inside another operating system. |
| **Start-up** | Bootloader, kernel, init (such as systemd) and services. | You simply run `main.py`. There is no boot process. |
| **Processes and memory** | The kernel creates processes, schedules the CPU and manages memory. | There are no processes of its own. Commands are Python functions; only the terminal uses threads so that the window does not freeze. |
| **File system** | Real partitions (ext4, btrfs...) written to disk. | Python dictionaries in memory, which disappear when the program is closed. |
| **Users and permissions** | Several users, groups, root and permissions on every file. | One fixed user; the permissions shown by `ls -l` are just text. |
| **Programs and packages** | Thousands of packages (apt, pacman...) and any program you install. | Only the applications that were programmed into the project. |
| **Hardware and drivers** | Graphics cards, network, sound, USB, and so on. | None. The host system is what talks to the hardware. |
| **Networking** | A complete network stack inside the kernel. | Simulated, except for nmap, ping, dns and service, which use Python sockets. |

### 2.3 Why it is still a simulator

A real operating system has to take control of the machine: load itself at start-up, manage memory, schedule processes and talk to the hardware through drivers. Community projects such as **Redox OS** and **SerenityOS** do exactly that: they have their own kernel, file system and interface built from scratch, and they run directly on the hardware or in virtual machines.

Simulador-Linux takes the opposite path: it **runs on top of** an existing operating system (Windows, Linux or macOS) and depends on Python and Tkinter in order to exist. It imitates the *visible behaviour* of Linux (prompt, commands, windows, files), but none of those parts is the real mechanism. That is why it is, and remains, a simulator, and it is also what makes it an excellent study tool: you can see how things appear to work without having to write a kernel.

### 2.4 The history of Linux

- **1969 – Unix.** Ken Thompson and Dennis Ritchie, at Bell Labs, create Unix, the basis of almost every "Unix-like" system that followed.
- **1983 – The GNU Project.** Richard Stallman starts building a free operating system. Over time the project gathers a compiler, a shell and tools, but a complete kernel was still missing.
- **1987 – Minix.** Andrew Tanenbaum releases Minix, a small system for teaching, which inspired Linus Torvalds.
- **1991 – Linux is born.** Linus Torvalds, then a 21-year-old student at the University of Helsinki (Finland), starts the kernel as a hobby. On 25 August he announces the work on the comp.os.minix group, saying it was "just a hobby"; version 0.01 is published in September. The name "Linux" was given by Ari Lemmke, the FTP server administrator, because Linus had been thinking of calling the project "Freax".
- **1992 – Free licence.** The kernel moves to the GNU GPL, which made it possible to combine Linux with the GNU tools and opened the way for distributions.
- **1994 – Version 1.0.** The kernel is declared stable enough for wide use.
- **2005 – Git.** Linus also creates Git, a version-control system built for the development of the kernel itself. It is the foundation of GitHub, which is used in this project.
- **Today.** The Linux kernel is found in servers, mobile phones (Android is based on it), routers, cars and supercomputers. Since 2017, every system on the TOP500 list of supercomputers has run Linux.

### 2.5 Tux, the mascot

Linux's mascot is the penguin **Tux**. Linus Torvalds likes penguins; he says he was nibbled by a penguin at a zoo in Australia, an episode he jokingly called "penguinitis". In 1996, when the community was discussing a symbol for Linux, the penguin idea was backed by Linus. The image that became Tux was drawn by **Larry Ewing** using the GIMP program. The name "Tux" is credited to James Hughes and has a double meaning: it is said to be short for *Torvalds UniX* and it also recalls the *tuxedo*, since the penguin looks as if it is dressed for a party.

---

## Chapter 3 – AI

Three artificial intelligence tools supported the development of the project, each at a different stage. The aim was to speed up the work while keeping control, review and testing in the author's hands.

### 3.1 Claude AI – writing the code structure

**Claude AI** (by Anthropic) was used to write the structure of the program's code before review. Instead of starting from scratch, the author described what was wanted (for example, the grey login screen with a rounded field, the gradient wallpaper, the integration of Py-Nmap into the terminal) and received the ready-made structure, divided into modules. That code was then **reviewed and tested in the IDE**, which sped the process up considerably.

### 3.2 ChatGPT – organising GitHub and the README

**ChatGPT** (by OpenAI) was used to organise the GitHub repository, defining the folder layout and the file names so that the project would be well structured and look more professional. It was also used to write the `README.md`, the introductory page that appears at the front of the repository.

### 3.3 Gemini – research and up-to-date sources

**Gemini** (by Google) was used as a source of research on Linux across the internet. As a Google AI connected to search, it helps to find more up-to-date information on distributions, kernel versions and the history of the system, which was used to give the simulator more realism and to write this report.

### 3.4 Workflow

| Stage | Tool | Result |
|---|---|---|
| **Research** | Gemini | Up-to-date information on Linux and distributions. |
| **Writing the structure** | Claude AI | Code divided into packages, Tkinter interface and Py-Nmap integration. |
| **Review and testing** | PyCharm (author) | Running, fixing errors and final adjustments. |
| **Organisation and documentation** | ChatGPT | Organised repository and README.md. |
| **Publishing** | Git and GitHub | Version control and project updates. |

### 3.5 Human review is still necessary

AI-generated code does not remove the need for testing. During development, running the program in the IDE revealed problems that only appear when it is actually used, such as:

- an `ImportError` caused by a file (`comandos.py`) that was left incomplete when it was copied into the project;
- the interface freezing when the mouse was moved over the desktop icons, solved by replacing the highlight effect with a control based on the mouse position.

Each fault was spotted by the author, described to the AI and fixed in a new round, which shows that the gain in speed comes from combining automatic generation with careful review.

---

## Chapter 4 – IDE

### 4.1 PyCharm

The project was developed in **PyCharm**, JetBrains' IDE for Python. The main reasons for choosing it were its **ease of use** and its **integration with Git and GitHub**, which makes updating the project much easier.

### 4.2 Advantages for this project

- **Git and GitHub integration:** commit, push, pull, version comparison (diff) and change history are all done inside the IDE itself, without having to memorise commands.
- **Project tree:** the organisation into packages (`nucleo`, `interface`, `aplicativos`, `jogos`) is always visible, and PyCharm recognises the imports between them.
- **Built-in virtual environment:** the project's interpreter is kept isolated in a `.venv` managed by the IDE.
- **Real-time error highlighting:** warnings about non-existent names, broken imports and style problems even before running.
- **Run console:** shows the full error with clickable links to the exact line, which was essential for fixing the problems described in the previous chapter.
- **Debugger:** lets you pause the program and follow variables step by step.

In practice, the working cycle was: the structural code is generated by the AI, pasted into the IDE, run, corrected and, once stable, sent to GitHub with a commit, all without leaving PyCharm.

---

## Chapter 5 – V1.0 vs V2.0

### 5.1 General comparison

**V1.0** was a console program: everything happened in the system terminal, with numbered menus, no windows and no appearance of its own. **V2.0**, the current version, gained a complete graphical interface and the integration with Py-Nmap.

| Aspect | V1.0 (initial) | V2.0 (current) |
|---|---|---|
| **Interface** | No visual interface. It ran directly in the terminal, in text. | Graphical interface with Tkinter: lock screen, desktop, icons, windows. |
| **Input and output** | Numbered menus with `input()` and `print()`. | Buttons, fields and windows; no `print` in the applications. |
| **Network tools** | *nmap* and *ping* simulated, with fixed or random results. | Py-Nmap integrated: real TCP scan, TCP ping, DNS, service lookup, targets, export and its own shell. |
| **Terminal commands** | Basic set, with simulated networking. | 36 commands, background execution, colours, history, Tab completion and CTRL+C. |
| **Applications** | Text menus (calculator, calendar, folders, clock, games). | Graphical applications; clock with 8 time zones; browser with the calculator, bank and games inside; interface in 7 languages. |
| **Folders** | Fixed screens, not linked to the terminal. | Browse the same virtual file system as the terminal. |
| **Organisation** | 3 packages (aplicativos, jogos, nucleo), 17 files, 992 lines. | 4 packages (including `interface`), 30 code files, 3097 lines, plus Py-Nmap with 1167 lines. |

### 5.2 The look of V2.0

The figures below show the main windows of the current version: the terminal running a Py-Nmap scan, the built-in browser and the calendar.

<p align="center">
  <img src="imagens/figura-04-terminal-nmap.png" alt="Figure 4 – Terminal with an nmap scan" width="85%">
</p>
<p align="center"><em>Figure 4 – Terminal with an nmap scan (scan of 127.0.0.1, with local demonstration services).</em></p>

<p align="center">
  <img src="imagens/figura-05-navegador.png" alt="Figure 5 – Browser" width="85%">
</p>
<p align="center"><em>Figure 5 – Browser: built-in Calculator, Bank and Games platform pages.</em></p>

<p align="center">
  <img src="imagens/figura-06-calendario.png" alt="Figure 6 – Calendar" width="85%">
</p>
<p align="center"><em>Figure 6 – Calendar with month and year selection and the current day highlighted.</em></p>

### 5.3 Py-Nmap integration

Py-Nmap used to be a separate project: a TCP port scanner with service and banner detection, DNS resolution, ping, a target list, result export and settings. In V2.0 it became the module `nucleo/pynmap.py` and was connected to the terminal through `comandos.py`: the commands `nmap`, `ping`, `dns`, `service`, `target`, `results`, `export` and `config` use the same engine, and the `pynmap` command opens the tool's full shell, with `set`, `show` and `history`.

<p align="center">
  <img src="imagens/figura-07-comandos-py.png" alt="Figure 7 – Excerpt from comandos.py" width="75%">
</p>
<p align="center"><em>Figure 7 – Excerpt from comandos.py: the network commands call the Py-Nmap engine directly.</em></p>

Because the terminal is now a window rather than the system console, Py-Nmap had to be adapted: commands run in a separate thread, so that the interface does not freeze during a scan, and the text that used to go to the console is redirected to the window, keeping its colours. **CTRL+C** was implemented with a cancellation signal that interrupts the scan.

<p align="center">
  <img src="imagens/figura-08-terminal-py.png" alt="Figure 8 – Excerpt from terminal.py" width="85%">
</p>
<p align="center"><em>Figure 8 – Excerpt from terminal.py: the command runs in a thread, with its output redirected to the window.</em></p>

### 5.4 Removal of the print command

In V1.0, all communication with the user was done through the **print** command (and **input** to read answers). With the visual interface, that role passed to *widgets* (labels, buttons, fields and windows), so `print` stopped being necessary in the applications. Here is the same game, *heads or tails*, before and after:

<p align="center">
  <img src="imagens/figura-09-v1-cara-ou-coroa.png" alt="Figure 9 – V1.0: the heads-or-tails game in the console" width="70%">
</p>
<p align="center"><em>Figure 9 – V1.0: the heads-or-tails game in the console, with print and input.</em></p>

<p align="center">
  <img src="imagens/figura-10-v2-cara-ou-coroa.png" alt="Figure 10 – V2.0: the same game as a graphical screen" width="85%">
</p>
<p align="center"><em>Figure 10 – V2.0: the same game as a graphical screen (excerpt), with no print at all.</em></p>

### 5.5 Count of lines with print

To measure the change, we counted the **lines of code that contain a `print(` call** in each file, in both versions (commented-out lines are not counted). The result, by V1.0 file and its V2.0 equivalents:

| File | V1.0 | V2.0 | Removed |
|---|---:|---:|---:|
| **terminal.py** | 47 | 44 | 3 |
| **jogos/roleta_russa.py** | 31 | 0 | 31 |
| **aplicativos/pastas.py** | 24 | 0 | 24 |
| **jogos/plataforma.py** | 15 | 0 | 15 |
| **nucleo/sistema_operacional.py** | 15 | 0 | 15 |
| **aplicativos/calendario.py** | 9 | 0 | 9 |
| **jogos/forca.py** | 9 | 0 | 9 |
| **aplicativos/calculadora.py** | 8 | 0 | 8 |
| **jogos/cara_ou_coroa.py** | 8 | 0 | 8 |
| **jogos/pergunta_resposta.py** | 8 | 0 | 8 |
| **aplicativos/navegador.py** | 7 | 0 | 7 |
| **jogos/adivinhacao.py** | 6 | 0 | 6 |
| **aplicativos/relogio.py** | 4 | 0 | 4 |
| **nucleo/gerador_senha.py** | 3 | 3 | 0 |
| **main.py** | 1 | 1 | 0 |
| **TOTAL** | **195** | **48** | **147** |

**Result: 147 lines with print were removed**, from 195 in V1.0 to 48 in V2.0, a reduction of 75.4%. All the games, the calculator, the calendar, the folders, the browser, the clock and the login system ended up with zero print calls.

The prints that remain have a reason:

- **44 in the terminal** (`comandos.py` and `terminal.py`): the terminal imitates the behaviour of a real terminal, which writes text. Here `print` is redirected to the terminal window, not to the console.
- **3 in gerador_senha.py and 1 in main.py:** start-up messages on the developer's console, before the window opens (for example, the generated password).

> *Note:* the file `pynmap.py` (49 lines with print) is not part of the comparison, as it did not exist in V1.0. It still uses print, which the graphical terminal captures and shows in the window. Counting it, V2.0 would have 97 lines with print.

In short, V2.0 swapped simple text output for a complete interface and added real networking tools, which grew the project from 992 to 4264 lines, including Py-Nmap, but left the applications' code better organised and independent of the console.

---

## Chapter 6 – Update: languages, bank and Snake

After the arrival of the graphical interface, V2.0 received an update with four new features: more time zones, language settings, a bank using each country's currency, and the Snake game with a skin shop.

### 6.1 New time zones

The desktop clock went from six to eight cities, with the addition of **Berlin (Germany)** and **London (United Kingdom)**. Times use the `zoneinfo` module, which takes daylight saving time into account. If the time-zone database is not installed, as can happen on Windows without the `tzdata` package, the clock uses a fixed offset.

<p align="center">
  <img src="imagens/figura-11-fusos-horarios.png" alt="Figure 11 – Time zones" width="85%">
</p>
<p align="center"><em>Figure 11 – Time-zone selection, now with Berlin and London.</em></p>

### 6.2 Settings and languages

A **gear** in the top-right corner of the desktop opens the language selection. There are seven options: Brazilian Portuguese, American English, British English, Mandarin, Japanese, Russian and German. The change is immediate and covers the desktop, open windows, games, lock screen and date format.

In the code, texts are still written in Portuguese and pass through the `t()` function in `nucleo/idiomas.py`, which looks up the translation in `nucleo/traducoes.py`. If a text has no translation, it appears in Portuguese without interrupting the program. The content of the terminal is not translated.

<p align="center">
  <img src="imagens/figura-12-configuracoes-idioma.png" alt="Figure 12 – Language settings" width="85%">
</p>
<p align="center"><em>Figure 12 – Settings: language selection, with the matching country and currency.</em></p>

### 6.3 Bank and currencies

The browser gained the `navegador://banco` page, which shows the balance, country, currency, minimum wage and statement. The language determines the account displayed: each country has its own, and it starts with the minimum wage defined in the project. There is no currency conversion, so spending from one account does not affect the others.

| Language | Country | Currency | Opening balance |
|---|---|---|---:|
| **Portuguese (BR)** | Brazil | Real | R$ 1.743,00 |
| **American English** | United States | Dollar | $1,160.00 |
| **British English** | United Kingdom | Pound | £2,290.00 |
| **Mandarin** | China | Yuan | ¥2,740.00 |
| **Japanese** | Japan | Yen | ¥188,320 |
| **Russian** | Russia | Rouble | 28 935,00 ₽ |
| **German** | Germany | Euro | 2.214,33 € |

Amounts are stored as whole numbers, in cents, to avoid rounding errors.

<p align="center">
  <img src="imagens/figura-13-banco.png" alt="Figure 13 – Bank" width="85%">
</p>
<p align="center"><em>Figure 13 – The bank in Portuguese, with the statement after buying two skins.</em></p>

<p align="center">
  <img src="imagens/figura-14-banco-em-ingles.png" alt="Figure 14 – Bank in British English" width="85%">
</p>
<p align="center"><em>Figure 14 – The same page in British English: text, date and currency follow the language.</em></p>

### 6.4 Snake and the skin shop

The platform now has six games. In **Snake**, the player moves with the arrow keys or WASD, pauses with the space bar and sees the speed increase with the score. Next to the board is the shop, with eight skins: Classic is free and the others are paid for with the bank balance. Without enough balance, the purchase is refused. A purchased skin can be used in any language.

Prices follow **purchasing power**: instead of converting a fixed amount, each skin costs a percentage of the country's minimum wage, rounded in the local currency. It therefore weighs practically the same on the player's pocket in every country.

| Skin | % of wage | Brazil | USA | United Kingdom | China | Japan | Russia | Germany |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Coral snake** | 1% | R$ 17,00 | $12.00 | £23.00 | ¥27.00 | ¥1,900 | 290,00 ₽ | 22,00 € |
| **Neon** | 2% | R$ 35,00 | $23.00 | £46.00 | ¥55.00 | ¥3,800 | 580,00 ₽ | 44,00 € |
| **Tiger** | 3% | R$ 52,00 | $35.00 | £69.00 | ¥82.00 | ¥5,600 | 870,00 ₽ | 66,00 € |
| **Ice** | 5% | R$ 87,00 | $58.00 | £114.00 | ¥137.00 | ¥9,400 | 1 450,00 ₽ | 111,00 € |
| **Rainbow** | 8% | R$ 139,00 | $93.00 | £183.00 | ¥219.00 | ¥15,100 | 2 310,00 ₽ | 177,00 € |
| **Golden** | 12% | R$ 209,00 | $139.00 | £275.00 | ¥329.00 | ¥22,600 | 3 470,00 ₽ | 266,00 € |
| **Dragon** | 20% | R$ 349,00 | $232.00 | £458.00 | ¥548.00 | ¥37,700 | 5 790,00 ₽ | 443,00 € |

<p align="center">
  <img src="imagens/figura-15-jogo-da-cobrinha.png" alt="Figure 15 – Snake game" width="85%">
</p>
<p align="center"><em>Figure 15 – Snake with the Rainbow skin in use and the shop alongside.</em></p>

### 6.5 What changed in the code

| New file | Responsibility |
|---|---|
| **nucleo/idiomas.py** | Current language, text translation, and date and money formats. |
| **nucleo/traducoes.py** | Table with the interface translations. |
| **nucleo/banco.py** | Accounts, balances, debits and purchasing-power prices. |
| **aplicativos/banco.py** | Bank page in the browser. |
| **aplicativos/configuracoes.py** | Language selection window. |
| **jogos/cobrinha.py** | Snake game and skin shop. |

Another 18 files were changed, mainly to use the translations. Not counting Py-Nmap, the project went from 24 to 30 files and from 2330 to 3097 lines. No new `print` was added.
