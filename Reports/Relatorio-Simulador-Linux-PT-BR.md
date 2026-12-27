<div align="center">

# Simulador-Linux

autor: CyberMota

</div>

---

## Sumário

- [Capítulo 1 – O que é?](#capítulo-1--o-que-é)
  - [1.1 Visão geral](#11-visão-geral)
  - [1.2 Funções do simulador](#12-funções-do-simulador)
  - [1.3 Distribuições que inspiraram o projeto](#13-distribuições-que-inspiraram-o-projeto)
  - [1.4 Estrutura do projeto](#14-estrutura-do-projeto)
  - [1.5 Limitações](#15-limitações)
- [Capítulo 2 – Simulador-Linux x Linux Real](#capítulo-2--simulador-linux-x-linux-real)
  - [2.1 O que é o Linux de verdade](#21-o-que-é-o-linux-de-verdade)
  - [2.2 Principais diferenças](#22-principais-diferenças)
  - [2.3 Por que continua sendo um simulador](#23-por-que-continua-sendo-um-simulador)
  - [2.4 A história do Linux](#24-a-história-do-linux)
  - [2.5 Tux, o mascote](#25-tux-o-mascote)
- [Capítulo 3 – IA](#capítulo-3--ia)
  - [3.1 Claude AI – escrita da estrutura do código](#31-claude-ai--escrita-da-estrutura-do-código)
  - [3.2 ChatGPT – organização do GitHub e README](#32-chatgpt--organização-do-github-e-readme)
  - [3.3 Gemini – pesquisa e fontes atualizadas](#33-gemini--pesquisa-e-fontes-atualizadas)
  - [3.4 Fluxo de trabalho](#34-fluxo-de-trabalho)
  - [3.5 A revisão humana continua necessária](#35-a-revisão-humana-continua-necessária)
- [Capítulo 4 – IDE](#capítulo-4--ide)
  - [4.1 PyCharm](#41-pycharm)
  - [4.2 Vantagens para este projeto](#42-vantagens-para-este-projeto)
- [Capítulo 5 – V1.0 x V2.0](#capítulo-5--v10-x-v20)
  - [5.1 Comparação geral](#51-comparação-geral)
  - [5.2 Aparência da V2.0](#52-aparência-da-v20)
  - [5.3 Integração com o Py-Nmap](#53-integração-com-o-py-nmap)
  - [5.4 A retirada do comando print](#54-a-retirada-do-comando-print)
  - [5.5 Contagem de linhas com print](#55-contagem-de-linhas-com-print)
- [Capítulo 6 – Atualização: idiomas, banco e cobrinha](#capítulo-6--atualização-idiomas-banco-e-cobrinha)
  - [6.1 Novos fusos horários](#61-novos-fusos-horários)
  - [6.2 Configurações e idiomas](#62-configurações-e-idiomas)
  - [6.3 Banco e moedas](#63-banco-e-moedas)
  - [6.4 Jogo da cobrinha e loja de skins](#64-jogo-da-cobrinha-e-loja-de-skins)
  - [6.5 O que mudou no código](#65-o-que-mudou-no-código)

---

## Capítulo 1 – O que é?

### 1.1 Visão geral

O **Simulador-Linux** é um programa escrito em Python que reproduz, dentro de uma janela, a experiência de usar um sistema Linux. Ao executá-lo, o usuário passa por uma tela de bloqueio com senha, chega a uma área de trabalho e pode abrir aplicativos como terminal, navegador, gerenciador de pastas, calendário e jogos, tudo funcionando em um único programa iniciado pelo arquivo `main.py`.

É um projeto autoral de estudo. Ele reúne, em um só lugar, lógica de programação, orientação a objetos, interfaces gráficas com Tkinter, concorrência (threads), redes (sockets) e organização de código em pacotes. Não depende de bibliotecas externas: usa apenas a biblioteca padrão do Python.

<p align="center">
  <img src="imagens/figura-01-tela-de-bloqueio.png" alt="Figura 1 – Tela de bloqueio" width="85%">
</p>
<p align="center"><em>Figura 1 – Tela de bloqueio: campo de senha branco com bordas arredondadas e, logo abaixo, a senha gerada (senha de exemplo).</em></p>

### 1.2 Funções do simulador

| Módulo | O que faz |
|---|---|
| **Tela de bloqueio** | Gera automaticamente uma senha segura de 12 caracteres (maiúsculas, minúsculas, números e símbolos, com o módulo `secrets`). São 5 tentativas; ao errar a quinta, a tela fica vermelha e o programa se encerra sozinho. |
| **Área de trabalho** | Papel de parede em degradê vermelho e preto, relógio centralizado no topo (clique para trocar o fuso: Brasília, Paris, Pequim, Tóquio, Moscou, Washington, Berlim ou Londres), engrenagem de configurações e ícones de acesso na lateral direita. |
| **Terminal** | Interpretador com 36 comandos: arquivos (ls, cd, mkdir, touch, cat, echo, rm), sistema (neofetch, uname, uptime, whoami, history, theme, passwd) e rede (nmap, ping, dns, service, target, results, export, config, pynmap). |
| **Pastas** | Gerenciador gráfico que navega no mesmo sistema de arquivos virtual do terminal: o que se cria com `mkdir` ou `touch` aparece na janela. |
| **Navegador** | Navegador interno com três páginas: calculadora (+, −, ×, ÷ com bloqueio de divisão por zero), banco e plataforma de jogos. |
| **Calendário** | Calendário mensal com escolha de mês e ano, botões de navegação e destaque do dia atual. |
| **Configurações** | Escolha entre sete idiomas, que também definem a moeda e a conta do banco. |
| **Jogos** | Adivinhação, cara ou coroa, pergunta e resposta, forca, roleta russa e cobrinha. |

<p align="center">
  <img src="imagens/figura-02-area-de-trabalho.png" alt="Figura 2 – Área de trabalho" width="85%">
</p>
<p align="center"><em>Figura 2 – Área de trabalho: relógio no topo, botão de bloqueio, engrenagem de configurações e ícones de Pastas, Navegador, Terminal e Calendário.</em></p>

### 1.3 Distribuições que inspiraram o projeto

O simulador não copia uma distribuição específica, mas toma emprestadas ideias de três delas, cada uma contribuindo com uma parte da identidade do projeto:

| Distribuição | Origem | O que inspirou no simulador |
|---|---|---|
| **Arch Linux** | Criada por Judd Vinet; primeira versão em 2002. Distribuição minimalista, com atualizações contínuas (rolling release) e gerenciador de pacotes pacman. | O comando `neofetch` exibe um sistema "Arch Linux" com kernel no estilo `6.11.6-arch1-1` e contagem de pacotes do pacman. O espírito do projeto também vem do Arch: o terminal é o centro do sistema. |
| **Kali Linux** | Lançada em 2013 pela Offensive Security (hoje OffSec), sucessora do BackTrack. Baseada no Debian e voltada a testes de segurança e redes. | O prompt de duas linhas, no formato `┌──(usuário㉿host)-[pasta]`, e o foco em ferramentas de rede, com a integração do Py-Nmap. |
| **Ubuntu** | Lançado em 2004 pela Canonical, de Mark Shuttleworth. Baseado no Debian e conhecido pela facilidade de uso. | A ideia de uma área de trabalho amigável, em que navegador, arquivos, calendário e relógio ficam a um clique, pensada para quem está começando. |

### 1.4 Estrutura do projeto

O código é dividido em quatro pacotes, cada um com uma responsabilidade, mais o ponto de entrada `main.py`:

```text
Simulador-Linux/
├── main.py                    ponto de entrada
├── nucleo/                    regras do sistema
│   ├── cores.py               cores ANSI do terminal
│   ├── gerador_senha.py       geração da senha segura
│   ├── sistema_arquivos.py    sistema de arquivos virtual (em memória)
│   ├── sistema_operacional.py sessão, telas e janelas
│   ├── idiomas.py   traducoes.py   banco.py
│   └── pynmap.py              motor de rede Py-Nmap
├── interface/                 aparência (Tkinter)
│   ├── tema.py   icones.py   janela.py
│   ├── tela_login.py          tela de bloqueio
│   └── area_trabalho.py       papel de parede, relógio e ícones
├── aplicativos/               programas do sistema
│   ├── comandos.py            interpretador de comandos
│   ├── terminal.py   navegador.py   calculadora.py
│   ├── calendario.py   pastas.py   relogio.py
│   └── configuracoes.py   banco.py
└── jogos/                     plataforma e os 6 jogos
```

O arquivo de entrada é curto: gera a senha, cria a janela principal e entrega o controle ao sistema.

<p align="center">
  <img src="imagens/figura-03-main-py.png" alt="Figura 3 – Arquivo main.py" width="70%">
</p>
<p align="center"><em>Figura 3 – Arquivo main.py, ponto de entrada do projeto.</em></p>

### 1.5 Limitações

Por ser uma simulação feita em Python, o projeto tem limites que é importante deixar claros:

- **Sistema de arquivos em memória:** tudo o que é criado no terminal ou nas pastas se perde quando o programa é fechado. O mesmo vale para saldo do banco, skins, recorde e idioma.
- **Terminal só em português:** a troca de idioma não traduz os comandos nem as respostas do terminal.
- **Comandos imitados:** cada comando é uma função em Python que reproduz o resultado esperado. Não existem processos, permissões reais ou pacotes instalados. O `sudo`, por exemplo, sempre nega o acesso.
- **Informações do sistema fictícias:** dados como CPU, memória e kernel mostrados pelo `neofetch` são valores fixos, não leituras da máquina.
- **Conjunto reduzido de comandos:** são 36 comandos, sem pipes (`|`), redirecionamentos além do `echo > arquivo` e scripts.
- **Rede parcialmente real:** `nmap`, `ping` e `dns` usam sockets de verdade, mas é um scan TCP simples (sem varredura SYN, detecção de sistema operacional ou scripts do Nmap original) e depende da rede e do sistema onde o programa roda.
- **Uso responsável:** varreduras de porta só devem ser feitas em equipamentos próprios ou com autorização.
- **Um único usuário e uma única sessão,** sem multitarefa de verdade entre aplicativos.

---

## Capítulo 2 – Simulador-Linux x Linux Real

### 2.1 O que é o Linux de verdade

Em sentido estrito, **Linux é um kernel**, o núcleo do sistema operacional. É ele que conversa diretamente com o hardware e oferece aos programas os serviços básicos: gerenciar processos e memória, controlar dispositivos por meio de drivers, organizar arquivos em discos, cuidar da rede e aplicar permissões de segurança. O que chamamos no dia a dia de "um Linux" é uma **distribuição**: o kernel somado a ferramentas (muitas delas do projeto GNU), gerenciador de pacotes, ambiente gráfico e aplicativos. Arch, Kali e Ubuntu são exemplos de distribuições.

### 2.2 Principais diferenças

| Aspecto | Linux real | Simulador-Linux |
|---|---|---|
| **Núcleo** | Kernel Linux, escrito principalmente em C, rodando com acesso total ao hardware. | Não há kernel. O programa é executado pelo interpretador do Python, dentro de outro sistema operacional. |
| **Inicialização** | Bootloader, kernel, init (como o systemd) e serviços. | Basta executar o `main.py`. Não existe processo de boot. |
| **Processos e memória** | O kernel cria processos, agenda a CPU e gerencia a memória. | Não há processos próprios. Os comandos são funções Python; só o terminal usa threads para não travar a janela. |
| **Sistema de arquivos** | Partições reais (ext4, btrfs...) gravadas em disco. | Dicionários Python em memória, que desaparecem ao fechar. |
| **Usuários e permissões** | Vários usuários, grupos, root e permissões em cada arquivo. | Um usuário fixo; as permissões exibidas no `ls -l` são apenas texto. |
| **Programas e pacotes** | Milhares de pacotes (apt, pacman...) e qualquer programa instalado. | Somente os aplicativos que foram programados no projeto. |
| **Hardware e drivers** | Placas de vídeo, rede, som, USB, etc. | Nenhum. Quem fala com o hardware é o sistema hospedeiro. |
| **Rede** | Pilha de rede completa no kernel. | Simulada, exceto nmap, ping, dns e service, que usam sockets do Python. |

### 2.3 Por que continua sendo um simulador

Um sistema operacional de verdade precisa assumir o controle da máquina: carregar-se na inicialização, gerenciar memória, agendar processos e conversar com o hardware por drivers. Projetos da comunidade como o **Redox OS** e o **SerenityOS** fazem exatamente isso: têm kernel próprio, sistema de arquivos e interface construídos do zero, e funcionam diretamente no hardware ou em máquinas virtuais.

O Simulador-Linux faz o caminho oposto: ele **roda sobre** um sistema operacional já existente (Windows, Linux ou macOS) e depende do Python e do Tkinter para existir. Ele imita o *comportamento visível* do Linux (prompt, comandos, janelas, arquivos), mas nenhuma dessas partes é o mecanismo real. É por isso que ele é, e continua sendo, um simulador, e é isso que o torna uma ótima ferramenta de estudo: dá para entender como as coisas parecem funcionar sem precisar escrever um kernel.

### 2.4 A história do Linux

- **1969 – Unix.** Ken Thompson e Dennis Ritchie, nos laboratórios Bell, criam o Unix, base de quase todos os sistemas "parecidos com Unix" que vieram depois.
- **1983 – Projeto GNU.** Richard Stallman inicia a criação de um sistema livre. Com o tempo, o projeto reúne compilador, shell e ferramentas, mas ainda faltava um kernel completo.
- **1987 – Minix.** Andrew Tanenbaum lança o Minix, um sistema pequeno para ensino, no qual Linus Torvalds se inspirou.
- **1991 – Nasce o Linux.** Linus Torvalds, então estudante de 21 anos na Universidade de Helsinque (Finlândia), começa o kernel como hobby. Em 25 de agosto anuncia o trabalho na lista comp.os.minix, dizendo que era "apenas um hobby"; a versão 0.01 é publicada em setembro. O nome "Linux" foi dado por Ari Lemmke, administrador do servidor FTP, pois Linus pensava em chamar o projeto de "Freax".
- **1992 – Licença livre.** O kernel passa a usar a GNU GPL, o que permitiu unir Linux e as ferramentas GNU e abriu caminho para as distribuições.
- **1994 – Versão 1.0.** O kernel é declarado estável o bastante para uso amplo.
- **2005 – Git.** Linus também cria o Git, sistema de controle de versão criado para o desenvolvimento do próprio kernel. É a base do GitHub, usado neste projeto.
- **Hoje.** O kernel Linux está em servidores, celulares (o Android é baseado nele), roteadores, carros e supercomputadores. Desde 2017, todos os sistemas da lista TOP500 de supercomputadores rodam Linux.

### 2.5 Tux, o mascote

O mascote do Linux é o pinguim **Tux**. Linus Torvalds gosta de pinguins; ele conta que foi mordiscado por um pinguim em um zoológico na Austrália, episódio que brincando chamou de "penguinitis". Em 1996, quando a comunidade discutia um símbolo para o Linux, a ideia do pinguim foi apoiada por Linus. A imagem que se tornou o Tux foi desenhada por **Larry Ewing** usando o programa GIMP. O nome "Tux" é atribuído a James Hughes e tem duplo sentido: seria uma abreviação de *Torvalds UniX* e também lembra o *tuxedo* (smoking), já que o pinguim parece estar vestido para uma festa.

---

## Capítulo 3 – IA

O desenvolvimento do projeto contou com o apoio de três ferramentas de inteligência artificial, cada uma em uma etapa diferente. O objetivo foi acelerar o trabalho, mantendo o controle, a revisão e os testes nas mãos do autor.

### 3.1 Claude AI – escrita da estrutura do código

O **Claude AI** (da Anthropic) foi utilizado para escrever o código da estrutura do programa antes da revisão. Em vez de começar do zero, o autor descrevia o que queria (por exemplo, a tela de login cinza com campo arredondado, o papel de parede em degradê, a integração do Py-Nmap ao terminal) e recebia a estrutura pronta, dividida em módulos. Esse código era então **revisado e testado na IDE**, o que acelerou bastante o processo.

### 3.2 ChatGPT – organização do GitHub e README

O **ChatGPT** (da OpenAI) foi usado para organizar o repositório do GitHub, definindo a divisão de pastas e os nomes dos arquivos, de modo que o projeto ficasse bem estruturado e com aparência mais profissional. Também foi usado na escrita do `README.md`, a página de apresentação que aparece na entrada do repositório.

### 3.3 Gemini – pesquisa e fontes atualizadas

O **Gemini** (do Google) foi usado como fonte de pesquisa sobre Linux na internet. Por ser uma IA do Google, ligada à busca, ajuda a encontrar informações mais atualizadas sobre distribuições, versões do kernel e história do sistema, usadas para dar realismo ao simulador e na escrita deste relatório.

### 3.4 Fluxo de trabalho

| Etapa | Ferramenta | Resultado |
|---|---|---|
| **Pesquisa** | Gemini | Informações atualizadas sobre Linux e distribuições. |
| **Escrita da estrutura** | Claude AI | Código dividido em pacotes, interface Tkinter e integração com o Py-Nmap. |
| **Revisão e testes** | PyCharm (autor) | Execução, correção de erros e ajustes finais. |
| **Organização e documentação** | ChatGPT | Repositório organizado e README.md. |
| **Publicação** | Git e GitHub | Versionamento e atualizações do projeto. |

### 3.5 A revisão humana continua necessária

Código gerado por IA não dispensa teste. Durante o desenvolvimento, a execução na IDE revelou problemas que só aparecem ao usar o programa de verdade, como:

- um `ImportError` causado por um arquivo (`comandos.py`) que ficou incompleto ao ser copiado para o projeto;
- um travamento da interface ao passar o mouse sobre os ícones da área de trabalho, resolvido ao trocar o efeito de destaque por um controle baseado na posição do mouse.

Cada falha foi identificada pelo autor, descrita à IA e corrigida em uma nova rodada, o que mostra que o ganho de velocidade vem da combinação entre geração automática e revisão cuidadosa.

---

## Capítulo 4 – IDE

### 4.1 PyCharm

O projeto foi desenvolvido no **PyCharm**, a IDE para Python da JetBrains. Os principais motivos da escolha foram a **simplicidade de uso** e a **integração com Git e GitHub**, que torna as atualizações do projeto muito mais fáceis.

### 4.2 Vantagens para este projeto

- **Integração com Git e GitHub:** commit, push, pull, comparação de versões (diff) e histórico de alterações feitos dentro da própria IDE, sem decorar comandos.
- **Árvore do projeto:** a organização em pacotes (`nucleo`, `interface`, `aplicativos`, `jogos`) fica sempre visível, e o PyCharm reconhece os imports entre eles.
- **Ambiente virtual integrado:** o interpretador do projeto fica isolado em um `.venv` gerenciado pela IDE.
- **Destaque de erros em tempo real:** avisos de nomes inexistentes, imports quebrados e problemas de estilo antes mesmo de rodar.
- **Console de execução:** mostra o erro completo com links clicáveis para a linha exata, o que foi essencial para corrigir os problemas relatados no capítulo anterior.
- **Depurador:** permite pausar o programa e acompanhar variáveis passo a passo.

Na prática, o ciclo de trabalho foi: o código estrutural é gerado pela IA, colado na IDE, executado, corrigido e, quando estável, enviado ao GitHub com um commit, tudo sem sair do PyCharm.

---

## Capítulo 5 – V1.0 x V2.0

### 5.1 Comparação geral

A **V1.0** era um programa de console: tudo acontecia no terminal do sistema, com menus numerados, sem janelas e sem aparência própria. A **V2.0**, a versão atual, ganhou interface gráfica completa e a integração com o Py-Nmap.

| Aspecto | V1.0 (inicial) | V2.0 (atual) |
|---|---|---|
| **Interface** | Sem interface visual. Rodava direto no terminal, em texto. | Interface gráfica com Tkinter: tela de bloqueio, área de trabalho, ícones, janelas. |
| **Entrada e saída** | Menus numéricos com `input()` e `print()`. | Botões, campos e janelas; sem `print` nos aplicativos. |
| **Ferramentas de rede** | *nmap* e *ping* simulados, com resultados fixos ou aleatórios. | Py-Nmap integrado: varredura TCP real, ping TCP, DNS, consulta de serviços, alvos, exportação e shell próprio. |
| **Comandos do terminal** | Conjunto básico, com rede simulada. | 36 comandos, execução em segundo plano, cores, histórico, Tab e CTRL+C. |
| **Aplicativos** | Menus de texto (calculadora, calendário, pastas, relógio, jogos). | Aplicativos gráficos; relógio com 8 fusos; navegador com calculadora, banco e jogos dentro; interface em 7 idiomas. |
| **Pastas** | Telas fixas, sem ligação com o terminal. | Navegam no mesmo sistema de arquivos virtual do terminal. |
| **Organização** | 3 pacotes (aplicativos, jogos, nucleo), 17 arquivos, 992 linhas. | 4 pacotes (com `interface`), 30 arquivos de código, 3097 linhas, mais o Py-Nmap com 1167 linhas. |

### 5.2 Aparência da V2.0

As figuras abaixo mostram as principais janelas da versão atual: o terminal executando uma varredura do Py-Nmap, o navegador interno e o calendário.

<p align="center">
  <img src="imagens/figura-04-terminal-nmap.png" alt="Figura 4 – Terminal com uma varredura nmap" width="85%">
</p>
<p align="center"><em>Figura 4 – Terminal com uma varredura nmap (varredura em 127.0.0.1, com serviços locais de demonstração).</em></p>

<p align="center">
  <img src="imagens/figura-05-navegador.png" alt="Figura 5 – Navegador" width="85%">
</p>
<p align="center"><em>Figura 5 – Navegador: páginas internas de Calculadora, Banco e Plataforma de jogos.</em></p>

<p align="center">
  <img src="imagens/figura-06-calendario.png" alt="Figura 6 – Calendário" width="85%">
</p>
<p align="center"><em>Figura 6 – Calendário com seleção de mês e ano e destaque do dia atual.</em></p>

### 5.3 Integração com o Py-Nmap

O Py-Nmap era um projeto separado: um scanner de portas TCP com detecção de serviços e banners, resolução de DNS, ping, lista de alvos, exportação de resultados e configurações. Na V2.0 ele virou o módulo `nucleo/pynmap.py` e foi ligado ao terminal por meio de `comandos.py`: os comandos `nmap`, `ping`, `dns`, `service`, `target`, `results`, `export` e `config` usam o mesmo motor, e o comando `pynmap` abre o shell completo da ferramenta, com `set`, `show` e `history`.

<p align="center">
  <img src="imagens/figura-07-comandos-py.png" alt="Figura 7 – Trecho de comandos.py" width="75%">
</p>
<p align="center"><em>Figura 7 – Trecho de comandos.py: os comandos de rede chamam diretamente o motor do Py-Nmap.</em></p>

Como o terminal agora é uma janela, e não o console do sistema, foi preciso adaptar o Py-Nmap: os comandos rodam em uma thread separada, para não travar a interface durante uma varredura, e o texto que antes ia para o console é redirecionado para a janela, preservando as cores. O **CTRL+C** foi implementado por um sinal de cancelamento que interrompe a varredura.

<p align="center">
  <img src="imagens/figura-08-terminal-py.png" alt="Figura 8 – Trecho de terminal.py" width="85%">
</p>
<p align="center"><em>Figura 8 – Trecho de terminal.py: execução do comando em thread, com a saída redirecionada para a janela.</em></p>

### 5.4 A retirada do comando print

Na V1.0 toda a comunicação com o usuário era feita pelo comando **print** (e pelo **input** para ler respostas). Com a interface visual, esse papel passou a ser dos *widgets* (rótulos, botões, campos e janelas), então o `print` deixou de ser necessário nos aplicativos. Veja o mesmo jogo, *cara ou coroa*, antes e depois:

<p align="center">
  <img src="imagens/figura-09-v1-cara-ou-coroa.png" alt="Figura 9 – V1.0: jogo de cara ou coroa em console" width="70%">
</p>
<p align="center"><em>Figura 9 – V1.0: jogo de cara ou coroa em console, com print e input.</em></p>

<p align="center">
  <img src="imagens/figura-10-v2-cara-ou-coroa.png" alt="Figura 10 – V2.0: o mesmo jogo como tela gráfica" width="85%">
</p>
<p align="center"><em>Figura 10 – V2.0: o mesmo jogo como tela gráfica (trecho), sem nenhum print.</em></p>

### 5.5 Contagem de linhas com print

Para medir a mudança, foram contadas as **linhas de código que contêm uma chamada** `print(` em cada arquivo, nas duas versões (linhas comentadas não entram na conta). O resultado, por arquivo da V1.0 e seus equivalentes na V2.0:

| Arquivo | V1.0 | V2.0 | Removidas |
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

**Resultado: 147 linhas com print foram retiradas**, de 195 na V1.0 para 48 na V2.0, uma redução de 75.4%. Todos os jogos, a calculadora, o calendário, as pastas, o navegador, o relógio e o sistema de login ficaram com zero chamadas de print.

Os *prints* que restaram têm motivo:

- **44 no terminal** (`comandos.py` e `terminal.py`): o terminal imita o comportamento de um terminal real, que escreve texto. Aqui o `print` é redirecionado para a janela do terminal, não para o console.
- **3 em gerador_senha.py e 1 em main.py:** mensagens iniciais no console do desenvolvedor, antes de a janela abrir (por exemplo, a senha gerada).

> *Observação:* o arquivo `pynmap.py` (49 linhas com print) não entra na comparação, pois não existia na V1.0. Ele continua usando print, que o terminal gráfico captura e exibe na janela. Contando-o, a V2.0 teria 97 linhas com print.

Em resumo, a V2.0 trocou uma saída de texto simples por uma interface completa e acrescentou ferramentas de rede reais, o que aumentou o projeto de 992 para 4264 linhas, incluindo o Py-Nmap, mas deixou o código dos aplicativos mais organizado e sem dependência do console.

---

## Capítulo 6 – Atualização: idiomas, banco e cobrinha

Depois da chegada da interface gráfica, a V2.0 recebeu uma atualização com quatro novidades: mais fusos horários, configurações de idioma, um banco com a moeda de cada país e o jogo da cobrinha com loja de skins.

### 6.1 Novos fusos horários

O relógio da área de trabalho passou de seis para oito cidades, com a entrada de **Berlim (Alemanha)** e **Londres (Reino Unido)**. Os horários usam o módulo `zoneinfo`, que considera o horário de verão. Se a base de fusos não estiver instalada, como pode ocorrer no Windows sem o pacote `tzdata`, o relógio usa um deslocamento fixo.

<p align="center">
  <img src="imagens/figura-11-fusos-horarios.png" alt="Figura 11 – Fusos horários" width="85%">
</p>
<p align="center"><em>Figura 11 – Seleção de fuso horário, agora com Berlim e Londres.</em></p>

### 6.2 Configurações e idiomas

Uma **engrenagem** no canto superior direito da área de trabalho abre a escolha do idioma. São sete opções: português do Brasil, inglês americano, inglês britânico, mandarim, japonês, russo e alemão. A troca é imediata e atinge a área de trabalho, as janelas abertas, os jogos, a tela de bloqueio e o formato das datas.

No código, os textos continuam escritos em português e passam pela função `t()`, de `nucleo/idiomas.py`, que busca a tradução em `nucleo/traducoes.py`. Se um texto não tiver tradução, ele aparece em português, sem interromper o programa. O conteúdo do terminal não é traduzido.

<p align="center">
  <img src="imagens/figura-12-configuracoes-idioma.png" alt="Figura 12 – Configurações de idioma" width="85%">
</p>
<p align="center"><em>Figura 12 – Configurações: escolha do idioma, com o país e a moeda correspondentes.</em></p>

### 6.3 Banco e moedas

O navegador ganhou a página `navegador://banco`, que mostra saldo, país, moeda, salário mínimo e extrato. O idioma define a conta exibida: cada país tem a sua, e ela começa com o salário mínimo definido no projeto. Não há conversão entre moedas, portanto gastar em uma conta não altera as outras.

| Idioma | País | Moeda | Saldo inicial |
|---|---|---|---:|
| **Português (BR)** | Brasil | Real | R$ 1.743,00 |
| **Inglês americano** | Estados Unidos | Dólar | $1,160.00 |
| **Inglês britânico** | Reino Unido | Libra | £2,290.00 |
| **Mandarim** | China | Yuan | ¥2,740.00 |
| **Japonês** | Japão | Iene | ¥188,320 |
| **Russo** | Rússia | Rublo | 28 935,00 ₽ |
| **Alemão** | Alemanha | Euro | 2.214,33 € |

Os valores são guardados como números inteiros, em centavos, para evitar erros de arredondamento.

<p align="center">
  <img src="imagens/figura-13-banco.png" alt="Figura 13 – Banco" width="85%">
</p>
<p align="center"><em>Figura 13 – Banco em português, com o extrato após a compra de duas skins.</em></p>

<p align="center">
  <img src="imagens/figura-14-banco-em-ingles.png" alt="Figura 14 – Banco em inglês britânico" width="85%">
</p>
<p align="center"><em>Figura 14 – A mesma página em inglês britânico: textos, data e moeda acompanham o idioma.</em></p>

### 6.4 Jogo da cobrinha e loja de skins

A plataforma passou a ter seis jogos. Na **cobrinha**, o jogador se move com as setas ou WASD, pausa com a barra de espaço e vê a velocidade aumentar conforme a pontuação. Ao lado do tabuleiro fica a loja, com oito skins: a Clássica é gratuita e as demais são pagas com o saldo do banco. Sem saldo suficiente, a compra é recusada. Uma skin comprada pode ser usada em qualquer idioma.

Os preços seguem o **poder de compra**: em vez de converter um valor fixo, cada skin custa uma porcentagem do salário mínimo do país, arredondada na moeda local. Assim, ela pesa praticamente o mesmo no bolso em todos os países.

| Skin | % do salário | Brasil | EUA | Reino Unido | China | Japão | Rússia | Alemanha |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Coral** | 1% | R$ 17,00 | $12.00 | £23.00 | ¥27.00 | ¥1,900 | 290,00 ₽ | 22,00 € |
| **Neon** | 2% | R$ 35,00 | $23.00 | £46.00 | ¥55.00 | ¥3,800 | 580,00 ₽ | 44,00 € |
| **Tigre** | 3% | R$ 52,00 | $35.00 | £69.00 | ¥82.00 | ¥5,600 | 870,00 ₽ | 66,00 € |
| **Gelo** | 5% | R$ 87,00 | $58.00 | £114.00 | ¥137.00 | ¥9,400 | 1 450,00 ₽ | 111,00 € |
| **Arco-íris** | 8% | R$ 139,00 | $93.00 | £183.00 | ¥219.00 | ¥15,100 | 2 310,00 ₽ | 177,00 € |
| **Dourada** | 12% | R$ 209,00 | $139.00 | £275.00 | ¥329.00 | ¥22,600 | 3 470,00 ₽ | 266,00 € |
| **Dragão** | 20% | R$ 349,00 | $232.00 | £458.00 | ¥548.00 | ¥37,700 | 5 790,00 ₽ | 443,00 € |

<p align="center">
  <img src="imagens/figura-15-jogo-da-cobrinha.png" alt="Figura 15 – Jogo da cobrinha" width="85%">
</p>
<p align="center"><em>Figura 15 – Jogo da cobrinha com a skin Arco-íris em uso e a loja ao lado.</em></p>

### 6.5 O que mudou no código

| Arquivo novo | Responsabilidade |
|---|---|
| **nucleo/idiomas.py** | Idioma atual, tradução de textos e formatos de data e dinheiro. |
| **nucleo/traducoes.py** | Tabela com as traduções da interface. |
| **nucleo/banco.py** | Contas, saldos, débitos e preços por poder de compra. |
| **aplicativos/banco.py** | Página do banco no navegador. |
| **aplicativos/configuracoes.py** | Janela de escolha do idioma. |
| **jogos/cobrinha.py** | Jogo da cobrinha e loja de skins. |

Outros 18 arquivos foram alterados, principalmente para usar as traduções. Sem contar o Py-Nmap, o projeto passou de 24 para 30 arquivos e de 2330 para 3097 linhas. Nenhum `print` novo foi acrescentado.
