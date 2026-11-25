import pygame
import tkinter as tk
from classes.personagem import Personagem
import random
import time

root = tk.Tk()
root.withdraw()

# Tamanho da janelA
LARGURA = root.winfo_screenwidth()
ALTURA = root.winfo_screenheight() - 75

pygame.init()


tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("jogo base")

relogio = pygame.time.Clock()

fonte = pygame.font.Font(None, 60)

# Cores
AZUL = (0, 0, 255)
VERMELHO = (255, 0, 0)
VERDE = (0, 255, 0)
AMARELO = (255, 255, 0)
PRETO = (20, 20, 20)
BRANCO = (255, 255, 255)

# status de vida do jogador
vida = 50

# Jogador
jogador = pygame.Rect(LARGURA/2 - 25, ALTURA/2 - 25, 50, 50)
jogador_pos = pygame.Vector2(LARGURA/2 - 25, ALTURA / 2 - 25)
protagonista = Personagem(300, 50)
velocidade_jogador = protagonista.velocidade


bloco_verde_visivel = True
bloco_vermelho_visivel = True
bloco_amarelo_visivel = True

def criar_bloco(LARGURA, ALTURA):
    x = random.randint(0, LARGURA - 100)
    y = random.randint(0, ALTURA - 100)
    bloco = pygame.Rect(x, y, 50, 50)

    return bloco

bloco_parede = pygame.Rect(LARGURA - 200, 150, 25, 500)

bloco_verde = criar_bloco(LARGURA, ALTURA)
bloco_amarelo = criar_bloco(LARGURA, ALTURA)
bloco_vermelho = criar_bloco(LARGURA, ALTURA)

rodando = True

def reset():
    return True, True, True

while rodando:

    dt = relogio.tick(60) / 1000
    if not bloco_amarelo_visivel:        
        velocidade_jogador = protagonista.velocidade

    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    teclas = pygame.key.get_pressed()

    dx = 0
    dy = 0

    if teclas[pygame.K_RIGHT]:
        dx += 1
        if jogador.colliderect(bloco_parede):
            jogador.topleft = (round(jogador.x) - 100, round(jogador.y))
        
    if teclas[pygame.K_LEFT]:
        dx -= 1
        if  jogador.colliderect(bloco_parede):
            jogador.topleft = (round(jogador.x) + 100, round(jogador.y))
        
    if teclas[pygame.K_UP]:
        dy -= 1
        if jogador.colliderect(bloco_parede):
            jogador.topleft = (round(jogador.x), round(jogador.y) + 100)
        
    if teclas[pygame.K_DOWN]:
        dy += 1
        if jogador.colliderect(bloco_parede):
            jogador.topleft = (round(jogador.x), round(jogador.y) - 100)
        
    # botão r reseta os blocos
    if teclas[pygame.K_r]:
        # garante que o jogador não esteja em cima do bloco ao resetar
        if not jogador.colliderect(bloco_vermelho) and not jogador.colliderect(bloco_verde) and not jogador.colliderect(bloco_amarelo):
            bloco_amarelo_visivel, bloco_verde_visivel, bloco_vermelho_visivel = reset()
            bloco_verde = criar_bloco(LARGURA, ALTURA)
            bloco_amarelo = criar_bloco(LARGURA, ALTURA)
            bloco_vermelho = criar_bloco(LARGURA, ALTURA)
            protagonista.velocidade = 300
            time.sleep(0.2)


    # Normalização diagonal
    movimento = pygame.Vector2(dx, dy)

    if movimento.length() > 0:
        movimento = movimento.normalize()

    jogador_pos += movimento * velocidade_jogador * dt

    # Atualiza o retângulo do jogador
    jogador.topleft = (round(jogador_pos.x), round(jogador_pos.y))

    # Impede de sair da tela
    tela_rect = tela.get_rect()
    if not tela_rect.contains(jogador):
        jogador.clamp_ip(tela_rect)
        jogador_pos.update(jogador.x, jogador.y)

    # Colisão: some o bloco tocado
    if bloco_verde_visivel and jogador.colliderect(bloco_verde):
        bloco_verde_visivel = False
        protagonista.atualizar_vida(25)
    if bloco_vermelho_visivel and jogador.colliderect(bloco_vermelho):
        bloco_vermelho_visivel = False
        protagonista.atualizar_vida(-25)
    if bloco_amarelo_visivel and jogador.colliderect(bloco_amarelo):
        protagonista.atualizar_velocidade(300)  
        bloco_amarelo_visivel = False

    # Desenha o cenário
    tela.fill(PRETO)

    pygame.draw.rect(tela, AZUL, jogador)

    texto = fonte.render(
            "Vida " + str(protagonista.vida),
            True,
            VERMELHO
        )

    tela.blit(
            texto,
            (100, 100)
        )

    texto = fonte.render(
                "Velocidade " + str(protagonista.velocidade),
                True,
                AMARELO
            )
    
    tela.blit(
            texto,
            (100, 150)
        )

    if bloco_verde_visivel:
        pygame.draw.rect(tela, VERDE, bloco_verde)
    if bloco_vermelho_visivel:
        pygame.draw.rect(tela, VERMELHO, bloco_vermelho)
    if bloco_amarelo_visivel:
        pygame.draw.rect(tela, AMARELO, bloco_amarelo)

    pygame.draw.rect(tela, BRANCO, bloco_parede)

    pygame.display.flip()

pygame.quit()