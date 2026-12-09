import pygame
from constantes import SPRITE_COLETAVEL_FOLEGO, SPRITE_COLETAVEL_MUNICAO, SPRITE_COLETAVEL_VIDA

class HUD:
    def __init__(self, jogador):
        self.jogador = jogador
        self.fonte = pygame.font.SysFont("arial", 16, bold=True)
        self.fonte_municao = pygame.font.SysFont("arial", 22, bold=True)
        self.largura_barra = 240
        
        self.icone_la = self.jogador.animacoes_tiro["voando"][0]

        itens = {"vida" : SPRITE_COLETAVEL_VIDA, "folego" : SPRITE_COLETAVEL_FOLEGO, "municao" : SPRITE_COLETAVEL_MUNICAO}
        self.icone_itens = {
            tipo : pygame.transform.scale(pygame.image.load(caminho).convert_alpha(), (28, 28))
            for tipo, caminho in itens.items()
        }
        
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
    
    def texto_itens_coletados(self, tela, conteudo, fonte, cor, pos, ancora="topleft"):
        sombra = fonte.render(conteudo, True, (20, 20, 20))
        texto = fonte.render(conteudo, True, cor)
        
        rect = texto.get_rect(**{ancora: pos})
        tela.blit(sombra, (rect.x + 2, rect.y + 2))
        tela.blit(texto, rect)
        return rect
    
    def itens_coletados(self, tela, x, y_titulo, y_itens):
        largura_itens = 0
        itens_lista = list(self.jogador.itens_coletados.items())
        for i, (_, quantidade) in enumerate(itens_lista):
            largura_num = self.fonte_municao.size(str(quantidade))[0]
            largura_itens += 34 + largura_num
            if i < len(itens_lista) - 1:
                largura_itens += 20
        
        largura_titulo = self.fonte.size("Itens coletados:")[0]
        largura_conteudo = max(largura_itens, largura_titulo)
        altura_conteudo = (y_itens + 28) - y_titulo
        
        padding_x = 10
        padding_y = 8
        largura_box = largura_conteudo + (padding_x * 2)
        altura_box = altura_conteudo + (padding_y * 2)
        
        fundo = pygame.Surface((largura_box, altura_box), pygame.SRCALPHA)
        pygame.draw.rect(fundo, (25, 25, 25, 160), (0, 0, largura_box, altura_box), border_radius=8)
        pygame.draw.rect(fundo, (255, 255, 255, 120), (0, 0, largura_box, altura_box), 1, border_radius=8)
        tela.blit(fundo, (x - padding_x, y_titulo - padding_y))
        
        self.texto_itens_coletados(tela, "Itens coletados:", self.fonte, (255, 255, 255), (x, y_titulo), ancora="topleft")
        
        cursor_x = x
        for tipo, quantidade in self.jogador.itens_coletados.items():
            icone = self.icone_itens.get(tipo)
            if icone:
                tela.blit(icone, (cursor_x, y_itens))
            
            rect_qntd = self.texto_itens_coletados(tela, str(quantidade), self.fonte_municao, (255, 255, 255), (cursor_x + 34, y_itens + 14), ancora="midleft")
            
            cursor_x += rect_qntd.width + 54
    
    def desenhar(self, tela):
        largura_tela, altura_tela = tela.get_size()
        margem_x = 30
        margem_y = 45
        
        x_dir = largura_tela - self.largura_barra - margem_x
        y_folego = altura_tela - margem_y - 22
        y_vida = y_folego - 35
        y_municao = y_vida - 36
        
        self.vida(tela, x_dir, y_vida)
        self.folego(tela, x_dir, y_folego)
        self.municao(tela, x_dir, y_municao)
        
        y_itens = altura_tela - margem_y - 28
        y_titulo = y_itens - 24
        
        self.itens_coletados(tela, margem_x, y_titulo, y_itens)