import pygame

class HUD:
    def __init__(self, jogador):
        self.jogador = jogador
        self.fonte = pygame.font.SysFont("arial", 16, bold=True)
        
        sprite_la = self.jogador.animacoes_tiro["voando"][0]
        self.icone_cheio = pygame.transform.scale(sprite_la, (22, 22))
        
        self.icone_vazio = self.icone_cheio.copy()
        self.icone_vazio.set_alpha(65)
    
    def vida(self, tela, x, y):
        largura = 240
        altura = 28
        
        proporcao = self.jogador.vida / self.jogador.vida_maxima
        largura_atual = int(largura * proporcao)
        
        pygame.draw.rect(tela, (25, 25, 25), (x, y, largura, altura), border_radius=5)
        cor = (75, 200, 95) if proporcao > 0.3 else (220, 65, 65)
        if largura_atual > 0:
            pygame.draw.rect(tela, cor, (x, y, largura_atual, altura), border_radius=5)
            
        pygame.draw.rect(tela, (255, 255, 255), (x, y, largura, altura), 2, border_radius=5)
        texto = self.fonte.render(f"{self.jogador.vida} / {self.jogador.vida_maxima}", True, (255, 255, 255))
        texto_rect = texto.get_rect(center=(x + largura // 2, y + altura // 2))
        tela.blit(texto, texto_rect)
    
    def municao(self, tela, x, y):
        if self.jogador.recarregando:
            largura = 240
            altura = 20
            progresso = 1.0 - (self.jogador.cronometro_recarga / self.jogador.tempo_recarga_pente)
            progresso = max(0.0, min (1.0, progresso))
            
            pygame.draw.rect(tela, (25, 25, 25), (x, y, largura, altura), border_radius=4)
            pygame.draw.rect(tela, (255, 220, 80), (x, y, int(largura * progresso), altura), border_radius=4)
            pygame.draw.rect(tela, (255, 255, 255), (x, y, largura, altura), 1, border_radius=4)
            texto = self.fonte.render("Recarregando...", True, (255, 255, 255))
            tela.blit(texto, (x + largura + 10, y - 1))
            
        else:
            espaco = 24
            for i in range(self.jogador.municao_maxima):
                pos_x = x + (i * espaco)
                icone = self.icone_cheio if i < self.jogador.municao else self.icone_vazio
                tela.blit(icone, (pos_x, y))
                
    def folego(self, tela, x, y):
        largura = 240
        altura = 16
        
        proporcao = self.jogador.folego / self.jogador.folego_maximo
        largura_atual = int(largura * proporcao)
        
        pygame.draw.rect(tela, (25, 25, 25), (x, y, largura, altura), border_radius=4)
        
        cor = (210, 130, 50) if self.jogador.exausto else (70, 180, 235)
        
        if largura_atual > 0:
            pygame.draw.rect(tela, cor, (x, y, largura_atual, altura), border_radius=4)
            
        pygame.draw.rect(tela, (255, 255, 255), (x, y, largura, altura), 1, border_radius=4)
        
    def desenhar(self, tela):
        self.vida(tela, 20, 20)
        self.folego(tela, 20, 52)
        self.municao(tela, 20, 70)