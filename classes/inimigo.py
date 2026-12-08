import pygame

class Inimigo(pygame.sprite.Sprite):
    def __init__(self, x, y, vida, velocidade, dano, tamanho, cor, item_drop):
        super().__init__()
        self.vida = vida
        self.velocidade = velocidade
        self.dano = dano
        self.item_drop = item_drop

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
        direcao = alvo - posicao_atual

        if direcao.length() > 0:
            direcao = direcao.normalize()

        self.rect.x += direcao.x * self.velocidade * dt
        self.rect.y += direcao.y * self.velocidade * dt