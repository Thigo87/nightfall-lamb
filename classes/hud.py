import pygame

class HUD:
    def __init__(self, jogador):
        self.jogador = jogador
        self.fonte = pygame.font.SysFont("arial", 16, bold=True)
        self.fonte_municao = pygame.font.SysFont("arial", 22, bold=True)
        self.largura_barra = 240
        
        self.icone_la = self.jogador.animacoes_tiro["voando"][0]
    
    def vida(self, tela, x, y):
        altura = 28
        
        proporcao = self.jogador.vida / self.jogador.vida_maxima
        largura_atual = int(self.largura_barra * proporcao)
        
        pygame.draw.rect(tela, (25, 25, 25), (x, y, self.largura_barra, altura), border_radius=5)
        cor = (75, 200, 95) if proporcao > 0.3 else (220, 65, 65)
        if largura_atual > 0:
            pygame.draw.rect(tela, cor, (x, y, largura_atual, altura), border_radius=5)
            
        pygame.draw.rect(tela, (255, 255, 255), (x, y, self.largura_barra, altura), 2, border_radius=5)
        texto = self.fonte.render(f"{self.jogador.vida} / {self.jogador.vida_maxima}", True, (255, 255, 255))
        texto_rect = texto.get_rect(center=(x + self.largura_barra // 2, y + altura // 2))
        tela.blit(texto, texto_rect)
    
    def municao(self, tela, x, y):
        tela.blit(self.icone_la, (x, y))
        inicio_x = x + 38
        
        if self.jogador.recarregando:
            largura_recarga = self.largura_barra - 38
            altura_recarga = 20
            y_barra = y + (32 - altura_recarga) // 2
            progresso = 1.0 - (self.jogador.cronometro_recarga / self.jogador.tempo_recarga_pente)
            progresso = max(0.0, min (1.0, progresso))
            
            pygame.draw.rect(tela, (25, 25, 25), (inicio_x, y_barra, largura_recarga, altura_recarga), border_radius=4)
            pygame.draw.rect(tela, (255, 220, 80), (inicio_x, y_barra, int(largura_recarga * progresso), altura_recarga), border_radius=4)
            pygame.draw.rect(tela, (255, 255, 255), (inicio_x, y_barra, largura_recarga, altura_recarga), 1, border_radius=4)
        
        else:
            if self.jogador.municao == 0 and self.jogador.municao_inventario == 0:
                cor_texto = (220, 65, 65)
            elif self.jogador.municao == 0:
                cor_texto = (255, 220, 80)
            else:
                cor_texto = (255, 255, 255)

            conteudo = f"{self.jogador.municao} / {self.jogador.municao_inventario}"
            sombra = self.fonte_municao.render(conteudo, True, (20, 20, 20))
            texto = self.fonte_municao.render(conteudo, True, cor_texto)

            texto_rect = texto.get_rect(midleft=(inicio_x, y + 18))
            tela.blit(sombra, (texto_rect.x + 2, texto_rect.y + 2))
            tela.blit(texto, texto_rect)
            
                
    def folego(self, tela, x, y):
        altura = 16
        
        proporcao = self.jogador.folego / self.jogador.folego_maximo
        largura_atual = int(self.largura_barra * proporcao)
        
        pygame.draw.rect(tela, (25, 25, 25), (x, y, self.largura_barra, altura), border_radius=4)
        
        cor = (210, 130, 50) if self.jogador.exausto else (70, 180, 235)
        
        if largura_atual > 0:
            pygame.draw.rect(tela, cor, (x, y, largura_atual, altura), border_radius=4)
            
        pygame.draw.rect(tela, (255, 255, 255), (x, y, self.largura_barra, altura), 1, border_radius=4)
        
    def desenhar(self, tela):
        largura_tela, altura_tela = tela.get_size()
        margem_x = 30
        margem_y = 45
        
        x = largura_tela - self.largura_barra - margem_x
        y_folego = altura_tela - margem_y - 22
        y_vida = y_folego - 35
        y_municao = y_vida - 36
        
        self.vida(tela, x, y_vida)
        self.folego(tela, x, y_folego)
        self.municao(tela, x, y_municao)