import pygame
from classes.sprite_sheet import SpriteSheet
from constantes import *

class Inimigo(pygame.sprite.Sprite):
    def __init__(self, x, y, vida, velocidade, dano, tamanho, cor, item_drop, escala):
        super().__init__()
        self.vida = vida
        self.velocidade = velocidade
        self.dano = dano
        self.item_drop = item_drop

        self.image = pygame.Surface(tamanho)
        self.image.fill(cor)
        self.rect = self.image.get_frect(center=(x, y))
        
        if item_drop == "vida":
            sheet = SpriteSheet(SPRITE_INIMIGO_VERDE, 215, 216)
        elif item_drop == "folego":
            sheet = SpriteSheet(SPRITE_INIMIGO_AZUL, 215, 216)
        elif item_drop == "municao":
            sheet = SpriteSheet(SPRITE_INIMIGO_AMARELO, 215, 216)
        
        self.animacoes={
            "andando": {
                        "baixo": sheet.linha_animacao(linha=0, quantidade=4, escala=escala),
                        "esquerda": sheet.linha_animacao(linha=1, quantidade=4, escala=escala),
                        "direita": sheet.linha_animacao(linha=2, quantidade=4, escala=escala),
                        "cima": sheet.linha_animacao(linha=3, quantidade=4, escala=escala)
                        },   
                    }
        self.estado = "andando"
        self.direcao = OLHAR_INICIAL
        self.frame_atual=FRAME_ZERO
        self.velocidade_animacao=VELOCIDADE_ANIMACAO
        frames_iniciais = self.animacoes[self.estado][self.direcao]
        if frames_iniciais:
            self.image = frames_iniciais[0]
        else:
            self.image = pygame.Surface(tamanho)
            self.image.fill(cor)

        self.rect = self.image.get_frect(center=(x, y))


    def receber_dano(self, pontos):
        self.vida -= pontos
        if self.vida <= 0:
            self.kill()
            return True
        return False;

    def update(self, dt, posicao_jogador):
        alvo = pygame.Vector2(posicao_jogador)
        posicao_atual = pygame.Vector2(self.rect.center)
        vetor_direcao = alvo - posicao_atual

        if vetor_direcao.length() > 0:
            direcao_norm = vetor_direcao.normalize()
            self.rect.x += direcao_norm.x * self.velocidade * dt
            self.rect.y += direcao_norm.y * self.velocidade * dt

            # Escolhe a direção da animação com base no maior eixo de movimento
            if abs(direcao_norm.x) > abs(direcao_norm.y):
                self.direcao = "direita" if direcao_norm.x > 0 else "esquerda"
            else:
                self.direcao = "baixo" if direcao_norm.y > 0 else "cima"

        frames = self.animacoes[self.estado][self.direcao]
        self.frame_atual = (self.frame_atual + self.velocidade_animacao * dt) % len(frames)
        self.image = frames[int(self.frame_atual)]
        self.rect = self.image.get_frect(center=self.rect.center)