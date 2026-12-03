import pygame

class SpriteSheet:
    def __init__(self, arquivo, largura, altura):
        self.sheet = pygame.image.load(arquivo).convert_alpha()
        self.largura = largura
        self.altura = altura
    
    def linha_animacao(self, linha, quantidade, escala = 2):
        frames = []
        y = linha * self.altura
        
        for coluna in range(quantidade):
            x = coluna * self.largura
            recorte = pygame.Rect(x, y, self.largura, self.altura)
            frame_atual = self.sheet.subsurface(recorte)
            
            if escala != 1:
                novo_tamanho = (int(self.largura * escala), int(self.altura * escala))
                frame_atual = pygame.transform.scale(frame_atual, novo_tamanho)
                
            frames.append(frame_atual)
        
        return frames