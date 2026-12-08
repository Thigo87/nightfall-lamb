import pygame

class Projetil(pygame.sprite.Sprite):
    def __init__(self, posicao_inicial, direcao, frames, dano):
        super().__init__()
        self.direcao = direcao.normalize()
        self.frames = frames
        self.velocidade = 650
        self.dano = dano
        
        self.estado = "voando"
        self.frame = 0.0
        self.velocidade_animacao = 25
        
        self.image = self.frames[self.estado][0]      
        self.rect = self.image.get_frect(center = posicao_inicial)
    
    def impacto(self):
        if self.estado != "impacto":
            self.estado = "impacto"
            self.frame = 0.0
            self.velocidade_animacao = 30
        
    def animar(self, dt):
        animacoes = self.frames[self.estado]
        self.frame += self.velocidade_animacao * dt
        
        if self.frame >= len(animacoes):
            if self.estado == "impacto":
                self.kill()
                return
            
            self.frame = 0.0
        
        self.image = animacoes[int(self.frame)]
     
    def update(self, dt, tela_rect):
        if self.estado == "voando":
            self.rect.x += self.direcao.x * self.velocidade * dt
            self.rect.y += self.direcao.y * self.velocidade * dt

            if not tela_rect.contains(self.rect):
                self.rect.clamp_ip(tela_rect)
                self.impacto()
                
        self.animar(dt)
        