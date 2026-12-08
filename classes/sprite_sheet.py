import pygame

class SpriteSheet:
    def __init__(self, arquivo, largura, altura, margem_x=0, margem_y=0):
        self.sheet = pygame.image.load(arquivo).convert_alpha()
        self.largura = largura
        self.altura = altura
        self.margem_x = margem_x
        self.margem_y = margem_y
        
    def pegar_sprite(self, coluna, linha, escala=1):
        x = self.margem_x + (coluna * self.largura)
        y = self.margem_y + (linha * self.altura)
        
        imagem = pygame.Surface((self.largura, self.altura), pygame.SRCALPHA)
        imagem.blit(self.sheet, (0, 0), (x, y, self.largura, self.altura))
        
        if escala != 1:
            imagem = pygame.transform.scale(imagem, (int(self.largura * escala), int(self.altura * escala)))

        return imagem
    
    def linha_animacao(self, linha, quantidade, escala = 2):
        frames = []
        
        for coluna in range(quantidade):
            frames.append(self.pegar_sprite(coluna, linha, escala))
            
        return frames 