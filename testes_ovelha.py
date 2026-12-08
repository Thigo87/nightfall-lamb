import pygame
from personagem import Personagem
from hud import HUD

pygame.init()
tela = pygame.display.set_mode((800,600))
relogio = pygame.time.Clock()

ovelha = Personagem(150, 100, 400, 300, "./assets/sprites/lamb.png")
grupo = pygame.sprite.GroupSingle(ovelha)
tiros = pygame.sprite.Group()
hud = HUD(ovelha)

pygame.mouse.set_visible(False)

rodando = True

while rodando:
    dt = relogio.tick(60) / 1000.0
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_r:
                ovelha.recarga()
            
            #Tirar o que está entre "#" quando atualizar danos
            ###################################
            if evento.key == pygame.K_k:
                ovelha.atualizar_vida(-20)
            if evento.key == pygame.K_h:
                ovelha.atualizar_vida(20)
            ###################################
                
    if pygame.mouse.get_pressed()[0]:
        ovelha.atirar(tiros)
    
    grupo.update(dt, tela.get_rect())
    tiros.update(dt, tela.get_rect())
    
    tela.fill((45,55,45))
    grupo.draw(tela)
    ovelha.desenho_mira(tela)
    tiros.draw(tela)
    hud.desenhar(tela)
    pygame.display.flip()

pygame.quit()