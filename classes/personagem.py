import pygame
from classes.sprite_sheet import SpriteSheet
from classes.projetil import Projetil
from constantes import *

class Personagem(pygame.sprite.Sprite):
    def __init__(self, velocidade, vida, x, y, arquivo):
        super().__init__()
        
        self.velocidade_base = velocidade
        self.velocidade_corrida = velocidade * AUMENTO_VELOCIDADE
        self.velocidade = self.velocidade_base
        
        self.vida_maxima = vida
        self.vida = vida
        self.duracao_dano = DURACAO_DANO
        self.cronometro_dano = CRONOMETRO_ZERADO
        
        self.folego_maximo = FOLEGO_MAXIMO
        self.folego = self.folego_maximo
        self.gasto_folego = GASTO_FOLEGO
        self.recarga_folego = RECARGA_FOLEGO
        self.correndo = CORRENDO_INICIO
        self.exausto = EXAUSTO_INICIO
        
        self.municao_maxima = MUNICAO_MAXIMA
        self.municao = self.municao_maxima
        self.municao_inventario = MUNICAO_INVENTARIO
        self.recarregando = ESTA_RECARREGANDO
        self.tempo_recarga_pente = RECARGA_PENTE
        self.cronometro_recarga = CRONOMETRO_ZERADO
        
        sheet = SpriteSheet(arquivo, 88, 54, margem_x=2, margem_y=4)
        
        self.animacoes = {
            "andando": {
                "baixo": sheet.linha_animacao(linha=0, quantidade=6, escala=1),
                "esquerda": sheet.linha_animacao(linha=1, quantidade=6, escala=1),
                "direita": sheet.linha_animacao(linha=2, quantidade=6, escala=1),
                "cima": sheet.linha_animacao(linha=3, quantidade=6, escala=1)
            },
            "atirando": {
                "esquerda": sheet.linha_animacao(linha=4, quantidade=6, escala=1),
                "direita": sheet.linha_animacao(linha=5, quantidade=6, escala=1),
                "cima": sheet.linha_animacao(linha=6, quantidade=6, escala=1),
                "baixo": sheet.linha_animacao(linha=8, quantidade=6, escala=1)
            },
            "morrendo": sheet.linha_animacao(linha=7, quantidade=6, escala=1)
        }

        self.animacoes["parado"] = {
            "baixo": self.animacoes["andando"]["baixo"],
            "esquerda": self.animacoes["andando"]["esquerda"],
            "direita": self.animacoes["andando"]["direita"],
            "cima": self.animacoes["andando"]["cima"],
        }
        
        self.estado = ESTADO_INICIAL
        self.olhando = OLHAR_INICIAL
        self.frame_atual = FRAME_ZERO
        self.velocidade_animacao = VELOCIDADE_ANIMACAO
        
        self.image = self.animacoes[self.estado][self.olhando][0]
        self.rect = self.image.get_frect(center=(x, y))
        self.mira = pygame.Vector2(0, 1)
        self.tempo_recarga = TEMPO_RECARGA
        self.cronometro_tiro = CRONOMETRO_ZERADO
        
        self.duracao_anim_tiro = ANIMACAO_TIRO
        self.cronometro_anim_tiro = CRONOMETRO_ZERADO
        self.morto = ESTA_MORTO
        
        sheet_municao = SpriteSheet("./assets/sprites/municao.png", 32, 32)
        self.animacoes_tiro = {
            "voando": sheet_municao.linha_animacao(linha=1, quantidade=6, escala=1),
            "impacto": (
                sheet_municao.linha_animacao(linha=6, quantidade=6, escala=1)
                + sheet_municao.linha_animacao(linha=7, quantidade=6, escala=1)
            ),
        }
        
        self.itens_coletados = {"vida" : 0, "folego" : 0, "municao" : 0}

    def atualizar_vida(self, pontos):
        vida_anterior = self.vida
        self.vida = max(0, min(self.vida_maxima, self.vida + pontos))
        
        if self.vida < vida_anterior:
            self.cronometro_dano = self.duracao_dano
            
        if self.vida <= 0 and not self.morto:
            self.morto = True
            self.estado = "morrendo"
            self.frame_atual = 0.0
            self.cronometro_dano = 0.0
    
    def adicionar_municao(self, quantidade):
        self.municao_inventario += quantidade
    
    def recarga(self):
        if not self.recarregando and self.municao < self.municao_maxima and self.municao_inventario > 0:
            self.recarregando = True
            self.cronometro_recarga = self.tempo_recarga_pente
        
    def coletar_item(self, tipo, qntd=1):
        if tipo in self.itens_coletados:
            self.itens_coletados[tipo] += qntd
    
    def movimento(self):
        teclas = pygame.key.get_pressed()
        direcao = pygame.Vector2(0, 0)

        if teclas[pygame.K_w] or teclas[pygame.K_UP]:
            direcao.y -= 1
        if teclas[pygame.K_s] or teclas[pygame.K_DOWN]:
            direcao.y += 1
        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            direcao.x -= 1
        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            direcao.x += 1

        if direcao.length() > 0:
            direcao = direcao.normalize()

        return direcao
    
    def disparo(self):
        centro = pygame.Vector2(self.rect.center)
        
        return centro + self.mira * 45
    
    def atirar(self, projeteis):
        if self.morto or self.recarregando:
            return
        
        if self.municao <= 0:
            if self.municao_inventario > 0:
                self.recarga()
            return
        
        if self.cronometro_tiro <= 0:
            tiro = Projetil(self.disparo(), self.mira, self.animacoes_tiro, dano=10)
            projeteis.add(tiro)
            self.municao -= 1
            self.cronometro_tiro = self.tempo_recarga
            self.cronometro_anim_tiro = self.duracao_anim_tiro
            
            if self.municao <= 0:
                self.recarga()
    
    def atualizar_mira(self):
        posicao_mouse = pygame.Vector2(pygame.mouse.get_pos())
        centro_jogador = pygame.Vector2(self.rect.center)
        vetor = posicao_mouse - centro_jogador
        
        if vetor.length() > 15:
            self.mira = vetor.normalize()
    
    def desenho_mira(self, tela):
        saida = self.disparo()
        pygame.draw.circle(tela, (255, 255, 255), saida, 5)
        
        mx, my = pygame.mouse.get_pos()
        cor_mira = (255, 255, 255)
        pygame.draw.circle(tela, cor_mira, (mx, my), 10, 1)
        pygame.draw.line(tela, cor_mira, (mx - 14, my), (mx - 5, my), 1)
        pygame.draw.line(tela, cor_mira, (mx + 5, my), (mx + 14, my), 1)
        pygame.draw.line(tela, cor_mira, (mx, my - 15), (mx, my - 5), 1)
        pygame.draw.line(tela, cor_mira, (mx, my + 5), (mx, my + 15), 1)
            
    def animar(self, dt, direcao):
        if self.morto:
            frames_morte = self.animacoes["morrendo"]
            self.frame_atual += 8 * dt
            if self.frame_atual >= len(frames_morte):
                self.frame_atual = len(frames_morte) - 1
            
            self.image = frames_morte[int(self.frame_atual)]
            return
        
        ax, ay = abs(self.mira.x), abs(self.mira.y)
        if self.olhando in ("esquerda", "direita"):
            if ay > ax + 0.15:
                self.olhando = "baixo" if self.mira.y > 0 else "cima"
            else:
                self.olhando = "direita" if self.mira.x > 0 else "esquerda"
        else:
            if ax > ay + 0.15:
                self.olhando = "direita" if self.mira.x > 0 else "esquerda"
            else:
                self.olhando = "baixo" if self.mira.y > 0 else "cima"
                
        if self.cronometro_anim_tiro > 0:
            estado_atual = "atirando"
            vel_anim = 24
        elif direcao.length() > 0:
            estado_atual = "andando"
            vel_anim = self.velocidade_animacao
        else:
            estado_atual = "parado"
            vel_anim = 6

        if estado_atual != self.estado:
            self.estado = estado_atual
            
        direcao_atual = self.animacoes[self.estado][self.olhando]
        self.frame_atual += vel_anim * dt
        if self.frame_atual >= len(direcao_atual):
            self.frame_atual = 0.0
            
        self.image = direcao_atual[int(self.frame_atual)]
        if self.cronometro_dano > 0:
            imagem_dano = self.image.copy()
            imagem_dano.fill((255, 65, 65), special_flags=pygame.BLEND_RGB_MULT)
            self.image = imagem_dano
    
    def update(self, dt, tela_react):
        if self.morto:
            self.animar(dt, pygame.Vector2(0, 0))
            return
        
        if self.cronometro_dano > 0:
            self.cronometro_dano -= dt
            
        if self.cronometro_tiro > 0:
            self.cronometro_tiro -= dt
        
        if self.cronometro_anim_tiro > 0:
            self.cronometro_anim_tiro -= dt
        
        if self.municao <= 0 and not self.recarregando and self.municao_inventario > 0:
            self.recarga()
        
        if self.recarregando:
            self.cronometro_recarga -= dt
            if self.cronometro_recarga <= 0:
                falta = self.municao_maxima - self.municao
                transferir = min(falta, self.municao_inventario)
                self.municao += transferir
                self.municao_inventario -= transferir
                self.recarregando = False
        
        direcao = self.movimento()
        self.atualizar_mira()
        
        teclas = pygame.key.get_pressed()
        
        if (teclas[pygame.K_LSHIFT] or teclas[pygame.K_RSHIFT]) and direcao.length() > 0 and not self.exausto:
            self.correndo = True
            self.velocidade = self.velocidade_corrida
            self.velocidade_animacao = 16
            self.folego -= self.gasto_folego * dt
            
            if self.folego <= 0:
                self.folego = 0
                self.correndo = False
                self.exausto = True
        
        else:
            self.correndo = False
            self.velocidade = self.velocidade_base
            self.velocidade_animacao = 10
            self.folego = min(self.folego_maximo, self.folego + self.recarga_folego * dt)
            
            if self.exausto and self.folego >= 95:
                self.exausto = False
        
        self.rect.x += direcao.x * self.velocidade * dt
        self.rect.y += direcao.y * self.velocidade * dt
        self.rect.clamp_ip(tela_react)
        
        self.animar(dt, direcao)
        