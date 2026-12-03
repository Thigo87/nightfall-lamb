import pygame
from personagem import Personagem

pygame.init()
tela = pygame.display.set_mode((800,600))
relogio = pygame.time.Clock()

ovelha = Personagem(150, 100, 400, 300, "./assets/sprites/lamb.png")
grupo = pygame.sprite.GroupSingle(ovelha)

pygame.mouse.set_visible(False)
rodando = True
while rodando:
    dt = relogio.tick(60) / 1000.0
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    
    grupo.update(dt, tela.get_rect())
    
    tela.fill((45,55,45))
    grupo.draw(tela)
    ovelha.desenho_mira(tela)
    pygame.display.flip()

pygame.quit()