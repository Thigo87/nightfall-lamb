# Trilha dinâmica — Nightfall Lamb

Composição instrumental original inspirada na sonoridade eletrônica da referência, sem incorporar o áudio do vídeo. 84 BPM, 48 compassos, centro tonal de Sol sustenido menor / Si maior. Cada MP3 estéreo tem 137,142857 segundos de PCM a 44.100 Hz (6.048.000 quadros). As dez camadas foram compostas em uma única linha temporal, com variações harmônicas e de arranjo e caudas de áudio circularizadas.

## Camadas acumulativas

| Vida | Nova camada (as anteriores continuam) |
|---|---|
| 0–9 | Piano elétrico |
| 10–19 | Baixo |
| 20–29 | Bateria (bumbo/caixa) |
| 30–39 | Arpejo |
| 40–49 | Pad |
| 50–59 | Chimbal |
| 60–69 | Guitarra |
| 70–79 | Sintetizador |
| 80–89 | Cordas |
| 90–100 | Sinos |

O player começa com 100 de vida, portanto todas as camadas são audíveis inicialmente. A faixa base continua durante a animação de morte; ao entrar em GAME_OVER, todas param. No menu não toca. Uma nova partida reinicia a música.

## Integração

O ZIP completo já contém as mudanças em `main.py`. Para integrar somente a pasta `musica`, copie-a para a raiz do projeto e adicione:

```python
from musica import TrilhaDinamica
# Antes de pygame.init():
pygame.mixer.pre_init(44100, -16, 2, 512)
# Depois de pygame.init():
trilha = TrilhaDinamica()
# Ao entrar no estado JOGANDO:
trilha.iniciar(ovelha.vida)
# A cada frame, depois de atualizar dano e cura:
trilha.atualizar(ovelha.vida, dt)
# No GAME_OVER e antes de pygame.quit():
trilha.parar()
```

Só utiliza Pygame/Pygame-ce e a biblioteca padrão. O projeto usa Pygame-ce. As faixas são carregadas uma vez em memória (aprox. 231 MiB de PCM estéreo). Os canais 0–9 são reservados para música. A mudança de vida não reinicia nem recarrega arquivos. A transição de volume leva 220 ms. `loops=-1` mantém as faixas em repetição.

## Verificação e limitações

As dez faixas foram decodificadas com FFmpeg e têm exatamente o mesmo número de amostras. A classe valida se as durações decodificadas pelo próprio Pygame coincidem. O Pygame-ce não estava disponível no ambiente de geração: o teste de lógica usa canais simulados, não reprodução real. A inicialização de canais é consecutiva e o mixer pode introduzir uma diferença inicial de até um bloco de áudio (dependendo da plataforma); a reprodução e a ausência de lacunas MP3 precisam ser verificadas no ambiente do jogo. Não é garantida sincronização amostra a amostra por esta API. Se a plataforma não abrir MP3 como Sound, o jogo continua sem trilha e registra o erro.
