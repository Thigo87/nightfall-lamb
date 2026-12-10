# Nightfall Lamb

## Sobre o Projeto
**Nightfall Lamb** é um jogo desenvolvido em **Python** utilizando **Programação Orientada a Objetos**, para a disciplina de Introdução à Programação.

No jogo, o usuário controla uma ovelha em um mapa visto de cima, mirando e atirando com o mouse para derrotar sucessivas hordas de inimigos que a perseguem e causam dano a ela. Ao serem derrotados, os inimigos derrubam **três tipos distintos de objetos coletáveis**, cada um com um efeito próprio sobre a ovelha e com contagem individual.

O jogo conta com menu inicial, trilha sonora dinâmica, HUD de status (vida, fôlego, munição e contadores de coletáveis) e tela de fim de jogo com estatísticas gerais.

---

## Equipe e Divisão de Trabalho
- **José Luciano de Lima Júnior (jllj)** - 
  
  Criação e implementação da spritesheet do personagem principal e dos inimigos;

- **Luciano Galina de Medeiros Júnior (lgmj)** - 

  Reestruturação da `main.py`, criação das classes em `inimigo.py` e `coletável.py`, e implementação de colisões em `colisoes.py`;

- **Luiz Fernando Malta Nogueira (lfmn2)** -

  Criação e integração do mapa de fundo e da arte dos coletáveis; Criação e implementação de todos os menus e da lógica de estados do jogo em `main.py`;

- **Luiz Gabriel de Souza Barbosa Nascimento (lgbsn)** -

  Criação e implementação da trilha sonora dinâmica em camadas no jogo;

- **Luiz Henrique Ramos Costa (lhrc)** -

  Criação do protótipo inicial do jogo, implementação da lógica de hordas variadas e criação das estatísticas gerais da partida;

- **Thiago Luiz Oliveira Clemente da Silva (tlocs)** - 

  Criação e evolução das classes em `personagem.py` e `projetil.py`, e do sistema completo de HUD  de status do jogo. 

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

### Controles:
- **WASD** (ou **Setas**): movimentação da ovelha;
- **Shift**: correr;
- **Mouse**: mirar;
- **Botão esquerdo do mouse**: atirar;
- **R**: recarregar munição manualmente.

---

## Arquitetura do Projeto
O projeto segue uma organização modular separando recursos gráficos, classes de objetos, funções auxiliares e configurações fixas:

```
nightfall-lamb/
├── assets/
│   ├── imagens/
│   │   ├── mapa_jogo.png               # Mapa de fundo da arena
│   │   └── personagem_principal.jpg
│   └── sprites/
│       ├── lamb.png                    # Spritesheet da ovelha
│       ├── municao.png                 # Spritesheet dos projéteis
│       ├── lobo_amarelo.png            # Spritesheet do lobo (drop de munição)
│       ├── lobo_azul.png               # Spritesheet do lobo (drop de fôlego)
│       ├── lobo_verde.png              # Spritesheet do lobo (drop de vida)
│       ├── coletavel_vida.png          # Sprite do coletável de vida
│       ├── coletavel_folego.png        # Sprite do coletável de fôlego
│       ├── coletavel_municao.png       # Sprite do coletável de munição
│       └── instrucao_*.png             # Ícones de controles exibidos no menu
├── classes/
│   ├── personagem.py                   # Classe da ovelha
│   ├── projetil.py                     # Classe dos projéteis e animação de impacto
│   ├── sprite_sheet.py                 # Recorte de frames das spritesheets
│   ├── hud.py                          # Toda interface de HUD do jogo
│   ├── inimigo.py                      # Classe dos inimigos
│   ├── coletavel.py                    # Classes dos 3 coletáveis distintos
│   └── telas.py                        # Classes Botao, TelaInicio e TelaFim (menu e game over)
├── musica/
│   ├── faixas/                         # 10 faixas MP3 que compõem a trilha sonora dinâmica
│   └── trilha.py                       # Classe TrilhaDinamica (ajusta o volume das camadas pela vida)
├── utils/
│   ├── colisoes.py                     # Colisões de tiro, dano no jogador e coleta de itens
│   └── hordas.py                       # Sorteio de dificuldade e criação progressiva das hordas
├── screenshots/                        # Capturas de tela do jogo
├── constantes.py                       # Configurações fixas (janela, FPS, cores, atributos e diretórios)
├── main.py                             # Ponto de entrada, máquina de estados e loop principal do jogo
├── .gitignore                          # Ignora arquivos temporários do Python e do editor
└── README.md                           # Documentação e relatório final do projeto
```

---

## Ferramentas e Bibliotecas Utilizadas
- **Python:** linguagem obrigatória da disciplina;
- **Pygame-ce:** evolução do Pygame, escolhida pela facilidade em criar jogos 2D e principalmente ao suporte de **FRect** (que permite movimentação suave com coordenadas do tipo **float**);
- **time:** utilizada para registrar o tempo decorrido da partida;
- **random:** utilizada para gerar a aleatoriedade da geração das hordas;
- **Git e GitHub:** controle de versionamento e trabalho colaborativo do grupo com o uso de branches (main e secondary);
- **WhatsApp e Discord**: usados para comunicação e alinhamento da divisão de tarefas.

---

## Conceitos da Disciplina Aplicados
  - **Condicionais e operações básicas:** usados na máquina de estados das telas em main.py (MENU, JOGANDO, GAME_OVER), nas regras de corrida, recarga e limite de vida/fôlego em classes/personagem.py (max/min e abs), no operador ternário para mudar cores na classes/hud.py, nas f-strings e round() das estatísticas finais em main.py/classes/telas.py, nas checagens de colisão em utils/colisoes.py e no sorteio de dificuldade em utils/hordas.py;

  - **Laços de repetição:** o while rodando: em main.py administra o loop principal do jogo; laços for aparecem na leitura de eventos em main.py, nas verificações de colisão (utils/colisoes.py), na criação dos inimigos de cada horda (utils/hordas.py) e na exibição das estatísticas em classes/telas.py;

  - **Listas e tuplas:** listas armazenam os frames de animação recortados com .append() em classes/sprite_sheet.py e a configuração dos inimigos de cada horda em utils/hordas.py; tuplas são usadas para cores RGB, dimensões de tela/sprites e coordenadas (x, y) em constantes.py, utils/hordas.py e classes/personagem.py;

  - **Funções:** usadas para modularizar o código em utils/colisoes.py (verificar_tiros_inimigos, verificar_dano_jogador, verificar_coleta), utils/hordas.py (escolher_dificuldade, criador_de_horda, reiniciar_horda, iniciar_horda) e iniciar_nova_partida() em main.py;

  - **Dicionários:** usados em estatisticas e coletados (main.py), em self.animacoes e self.itens_coletados (classes/personagem.py), em estatisticas.items() para listar o resumo na tela final (classes/telas.py) e com .items(), .get() e enumerate() para posicionar ícones e contadores em classes/hud.py;

  - **Programação Orientada a Objetos:** aplicada na pasta classes/ para estruturar cada elemento do jogo (Personagem, Projetil, SpriteSheet, HUD, Inimigo, ColetavelVida, ColetavelFolego, ColetavelMunicao, Botao, TelaInicio e TelaFim), usando herança de pygame.sprite.Sprite nas entidades para manipular elas mais facilmente em grupos.

---

## Desafios, Erros e Lições Aprendidas
- **Qual foi o maior erro cometido durante o projeto? Como vocês lidaram com ele?**
  Subestimar o planejamento inicial de arquitetura, prazos e padronização de todo o código. Tanto nas primeiras versões quanto em etapas intermediárias (antes de padronizarmos constantes.py, utils/ e a máquina de estados das telas), o projeto cresceu sem alinhamento prévio adequado e detalhado de arquitetura, classes e organização de imports, o que gerou retrabalho e reestruturações, principalmente da main.py. Além disso, subestimamos o trabalho envolvido em ajustar spritesheets, corrigir imagens e preparar o sistema de áudio, o que acabou deixando as sprites dos inimigos e os sons para muito em cima da hora.
  Lidamos com tudo isso realinhando todo o projeto em grupo para garantir todos os requisitos obrigatórios funcionando primeiro: modularizamos o código com mais atenção, focamos nos ajustes finais e correção de bugs de jogabilidade e estatísticas e, em seguida, integramos as sprites dos inimigos e o áudio.

- **Qual foi o maior desafio enfrentado durante o projeto? Como vocês lidaram com ele?**
  Integrar em paralelo os códigos de uma equipe de 6 pessoas usando GitHub pela primeira vez. Ao mesclar telas, hordas, spritesheets, colisões, áudio, etc, surgiram conflitos de merge e bugs de integração, principalmente ao ter que encaixar as sprites dos inimigos e o sistema de áudio já muito perto da entrega. Lidamos com isso alinhando melhor todas as alterações em nossos meios de comunicação, centralizando o desenvolvimento para apenas a `branch secondary`, testando cada integração em passo-a-passo e corrigindo bugs em conjunto.

- **Quais as lições aprendidas durante o projeto?**
  Definir uma arquitetura limpa, padronizada e com prazos bem alinhados desde o primeiro dia economiza muito retrabalho e evita deixar integrações para cima da hora; usar Git com disciplina (respeitando o conceito de branch, lembrando de `git pull` frequente e commits esclarecidos) é essencial para o progresso adequado do projeto; e utilizar POO adequadamente pode facilitar bastante a divisão de tarefas de um grupo, sem que o código de um integrante "quebre" o de outro.


---

## Capturas de Tela

### Tela inicial
![Tela inicial](./screenshots/1_tela_inicial.png)

### Inimigos chegando
![Inimigos chegando](./screenshots/2_inimigos_chegando.png)

### Coletáveis na tela
![Todos os tipos de coletáveis na tela](./screenshots/3_drops_na_tela.png)

### Tela de fim de partida
![Tela de fim de partida](./screenshots/4_tela_de_fim.png)