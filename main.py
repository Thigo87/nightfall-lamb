import pygame
from constantes import *
from classes.personagem import Personagem
from classes.hud import HUD

pygame.init()

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption(TITULO_JANELA)

relogio = pygame.time.Clock()

tela_rect = tela.get_rect()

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

rodando = True
while rodando:
    dt = relogio.tick(FPS) / 1000.0

    # 1. Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_r:
                ovelha.recarga()

    # 2. Ação de atirar (botão esquerdo do mouse)
    if pygame.mouse.get_pressed()[0]:
        ovelha.atirar(tiros)

    # 3. Atualiza os objetos
    grupo_jogador.update(dt, tela_rect)
    tiros.update(dt, tela_rect)

    # 4. Desenha tudo na tela
    tela.fill(COR_FUNDO)
    grupo_jogador.draw(tela)
    tiros.draw(tela)
    ovelha.desenho_mira(tela)
    hud.desenhar(tela)

    # 5. Atualiza a tela
    pygame.display.flip()

pygame.quit()