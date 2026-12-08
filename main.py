import pygame
from constantes import *
from classes.personagem import Personagem
from classes.hud import HUD
from classes.inimigo import Inimigo
from utils.colisoes import *

pygame.init()

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption(TITULO_JANELA)

relogio = pygame.time.Clock()

tela_rect = tela.get_rect()

# Carrega e ajusta o tamanho do mapa ao tamanho da tela
mapa_original = pygame.image.load(SPRITE_MAPA).convert()
mapa_fundo = pygame.transform.scale(mapa_original, (LARGURA, ALTURA))

# Esconde o mouse (para mostrar só a mira)
pygame.mouse.set_visible(False)

# Cria a ovelha e a HUD
ovelha = Personagem(
    VELOCIDADE_JOGADOR,
    VIDA_JOGADOR,
    LARGURA/2,
    ALTURA/2,
    SPRITE_OVELHA,
)
hud = HUD(ovelha)

# Grupos dos sprites
grupo_jogador = pygame.sprite.GroupSingle(ovelha)
tiros = pygame.sprite.Group()
inimigos = pygame.sprite.Group();
coletaveis = pygame.sprite.Group()

# Teste com 3 inimigos (Apagar este trecho)
for x, y, drop in [(100, 100, "vida"), (900, 100, "folego"), (900, 600, "municao"), (200, 300, "vida"), (100, 0, "municao")]:
    inimigo = Inimigo(
        x,
        y,
        VIDA_INIMIGO,
        VELOCIDADE_INIMIGO,
        DANO_INIMIGO,
        TAMANHO_INIMIGO,
        COR_INIMIGO,
        drop
    )
    inimigos.add(inimigo)

# Variáveis globais
tempo_invencivel = 0.0
coletados = {
    "vida": 0,
    "folego": 0,
    "municao": 0,
}

rodando = True
while rodando:
    dt = relogio.tick(FPS) / 1000.0

    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_r:
                ovelha.recarga()

    # Ação de atirar (botão esquerdo do mouse)
    if pygame.mouse.get_pressed()[0]:
        ovelha.atirar(tiros)

    # Atualiza o cronômetro de invencibilidade
    if tempo_invencivel > 0:
        tempo_invencivel -= dt

    # Atualiza os objetos
    grupo_jogador.update(dt, tela_rect)
    tiros.update(dt, tela_rect)
    inimigos.update(dt, ovelha.rect.center)

    # Verifica as colisões
    verificar_tiros_inimigos(tiros, inimigos, coletaveis)
    tempo_invencivel = verificar_dano_jogador(ovelha, inimigos, tempo_invencivel)
    verificar_coleta(ovelha, coletaveis, coletados)

    # Desenha tudo na tela
    tela.blit(mapa_fundo, (0, 0))
    grupo_jogador.draw(tela)
    tiros.draw(tela)
    ovelha.desenho_mira(tela)
    inimigos.draw(tela)
    coletaveis.draw(tela)
    hud.desenhar(tela)

    # Atualiza a tela
    pygame.display.flip()

pygame.quit()