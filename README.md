# Nightfall Lamb

## Sobre o Projeto
**Nightfall Lamb** é um jogo desenvolvido em **Python** utilizando **Programação Orientada a Objetos**, para a disciplina de Introdução à Programação.

No jogo, o usuário controla uma ovelha em um mapa visto de cima, mirando e atirando com o mouse para derrotar inimigos que a perseguem e causam dano a ela. Ao serem derrotados, os inimigos derrubam **três tipos distintos de objetos coletáveis**, cada um com um efeito próprio sobre a ovelha e com contagem individual.

---

## Equipe e Divisão de Trabalho
- **José Luciano de Lima Júnior (jllj)** - 
- **Luciano Galina de Medeiros Júnior (lgmj)** -
- **Luiz Fernando Malta Nogueira (lfmn2)** -
- **Luiz Gabriel de Souza Barbosa Nascimento (lgbsn)** -
- **Luiz Henrique Ramos Costa (lhrc)** -
- **Thiago Luiz Oliveira Clemente da Silva (tlocs)** - 

---

## Como Instalar e Jogar

### Pré-requisitos e Instalação
O projeto utiliza a biblioteca **Pygame-ce** ao invés de **Pygame**.

> **Atenção:** caso você já tenha o **pygame** clássico instalado, desinstale-o antes de instalar o **pygame-ce** para evitar conflitos, pois ambos usam `"import pygame"`

1. Desinstale o **pygame** (se houver) e instale o **pygame-ce**:
```
pip uninstall pygame
pip install pygame-ce
```

2. Clone o repositório e acesse a pasta do projeto:
```
git clone https://github.com/Thigo87/nightfall-lamb.git
cd nightfall-lamb
```

3. Execute o jogo:
```
python main.py
```
*(Caso o **python** não esteja conseguindo utilizar **pygame-ce**, tente executar com `py main.py`.)*

### Controles
- **WASD** (ou **Setas**): movimentação da ovelha;
- **Shift**: correr;
- **Mouse**: mirar;
- **Botão esquerdo do mouse**: atirar;
- **R**: recarregar munição manualmente.

---

## Arquitetura do Projeto
O projeto segue uma organização modular separando recursos gráficos, classes de objetos, funções auxiliares e constantes:

```txt
nightfall-lamb/
├── assets/
│   ├── imagens/
│   └── sprites/
├── classes/
│   ├── personagem.py     # Classe da ovelha (movimento, mira, tiros, fôlego e vida)
│   ├── projetil.py       # Classe dos projéteis e animação de impacto
│   ├── sprite_sheet.py   # Recorte de frames de animação
│   ├── hud.py            # Interface de vida, fôlego e munição
│   ├── inimigo.py        # Classe dos inimigos (perseguição, dano e drop)
│   └── coletavel.py      # Classes dos 3 coletáveis e seus efeitos
├── utils/
│   └── colisoes.py       # Colisões de tiro, dano no jogador e coleta de itens
|   └── hordas.py         # Configuração das hordas 
├── constantes.py         # Configurações fixas do jogo (tela, FPS, cores, atributos)
└── main.py               # Ponto de entrada e loop principal do jogo
```

---

## Ferramentas e Bibliotecas Utilizadas
- **Python:** linguagem obrigatória da disciplina;
- **Pygame-ce:** evolução do Pygame, escolhida pela facilidade em criar jogos 2D, melhor desempenho e suporte a **frect** (que permite movimentação suave com coordenadas do tipo **float**);
- **Git e GitHub:** controle de versão e trabalho colaborativo do grupo usando branches;
- **WhatsApp e Discord**: usados para comunicação e alinhamento do grupo;

---

## Conceitos da Disciplina Aplicados
.

---

## Desafios, Erros e Lições Aprendidas
- **Qual foi o maior erro cometido durante o projeto? Como vocês lidaram com ele?**
.

- **Qual foi o maior desafio enfrentado durante o projeto? Como vocês lidaram com ele?**
.

- **Quais as lições aprendidas durante o projeto?**
.


---

## Capturas de Tela
.
