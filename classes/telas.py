import pygame
from constantes import *

class Botao:
    def __init__(self, texto, x, y, largura, altura, cor):
        self.texto = texto
        self.rect = pygame.Rect(0, 0, largura, altura)
        self.rect.center = (x, y)
        self.cor = cor
        self.fonte = pygame.font.SysFont("arial", 28, bold=True)

    def desenhar(self, tela):
        pygame.draw.rect(tela, self.cor, self.rect, border_radius=10)
        pygame.draw.rect(tela, (255, 255, 255), self.rect, width=2, border_radius=10)

        superficie_texto = self.fonte.render(self.texto, True, (255, 255, 255))
        rect_texto = superficie_texto.get_rect(center=self.rect.center)
        tela.blit(superficie_texto, rect_texto)

    def foi_clicado(self, pos_mouse):
        return self.rect.collidepoint(pos_mouse)

class TelaLore:
    def __init__(self):
        self.fonte_titulo = pygame.font.SysFont("arial", 46, bold=True)
        self.fonte_texto = pygame.font.SysFont("arial", 24)
        self.fonte_aviso = pygame.font.SysFont("arial", 20, italic=True)

        self.linhas_lore = [
            "Quando a noite caiu sobre a fazenda, o terror veio da floresta.",
            "Uma alcateia faminta atacou na escuridão e devorou todo o rebanho.",
            "Apenas uma pequena ovelha sobreviveu ao massacre.",
            "Agora, movida pela sede de vingança e armada com sua lã mágica,",
            "ela não descansará até caçar cada lobo antes do amanhecer.",
        ]

    def desenhar(self, tela, fundo):
        tela.blit(fundo, (0, 0))

        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 195))
        tela.blit(overlay, (0, 0))

        titulo = self.fonte_titulo.render("A HISTÓRIA", True, AMARELO)
        tela.blit(titulo, titulo.get_rect(center=(LARGURA // 2, 120)))

        y_atual = 230
        for linha in self.linhas_lore:
            texto = self.fonte_texto.render(linha, True, (240, 240, 240))
            tela.blit(texto, texto.get_rect(center=(LARGURA // 2, y_atual)))
            y_atual += 45

        aviso = self.fonte_aviso.render("Clique para continuar", True, (180, 180, 180))
        tela.blit(aviso, aviso.get_rect(center=(LARGURA // 2, ALTURA - 80)))

class TelaInstrucoes:
    def __init__(self):
        self.fonte_titulo = pygame.font.SysFont("arial", 46, bold=True)
        self.fonte_texto = pygame.font.SysFont("arial", 23)
        self.fonte_aviso = pygame.font.SysFont("arial", 20, italic=True)

        # Pares de (caminho_do_sprite, texto_da_instrucao) que vai aparecer na tela
        sprites_instrucoes = [
            ("./assets/sprites/instrucao_wasd.png", "Use as teclas WASD para se movimentar", (75, 55)),
            ("./assets/sprites/instrucao_r.png", "Aperte a tecla R para recarregar", (44, 44)),
            ("./assets/sprites/instrucao_shift.png", "Segure a tecla SHIFT para correr", (75, 44)),
            ("./assets/sprites/instrucao_mouse.png", "Controle a mira com o mouse e dispare no botão esquerdo", (75, 75)),
        ]

        # Carrega cada sprite e guarda junto com o texto correspondente
        self.itens_instrucoes = []
        for caminho, texto, self.tamanho_icone in sprites_instrucoes:
                img = pygame.image.load(caminho).convert_alpha()
                icone = pygame.transform.scale(img, self.tamanho_icone)
                self.itens_instrucoes.append((icone, texto))

    def desenhar(self, tela, fundo):
        tela.blit(fundo, (0, 0))

        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 195))
        tela.blit(overlay, (0, 0))

        titulo = self.fonte_titulo.render("INSTRUÇÕES", True, AZUL)
        tela.blit(titulo, titulo.get_rect(center=(LARGURA // 2, 105)))

        # Caixa central mais larga para comportar o ícone + texto alinhados
        painel = pygame.Rect(0, 0, 760, 330)
        painel.center = (LARGURA // 2, ALTURA // 2 - 5)
        pygame.draw.rect(tela, (30, 35, 30), painel, border_radius=12)
        pygame.draw.rect(tela, AZUL, painel, width=2, border_radius=12)

        y_atual = painel.top + 55
        x_icone = painel.left + 45
        x_texto = x_icone + self.tamanho_icone[0] + 40

        for icone, linha in self.itens_instrucoes:
            # Desenha o sprite centralizado verticalmente na linha
            rect_icone = icone.get_rect(midleft=(x_icone, y_atual))
            tela.blit(icone, rect_icone)

            # Desenha o texto logo à direita do sprite
            texto = self.fonte_texto.render(linha, True, (240, 240, 240))
            rect_texto = texto.get_rect(midleft=(x_texto, y_atual))
            tela.blit(texto, rect_texto)

            y_atual += 72

        aviso = self.fonte_aviso.render("Clique em qualquer lugar para voltar ao menu...", True, (180, 180, 180))
        tela.blit(aviso, aviso.get_rect(center=(LARGURA // 2, ALTURA - 75)))

class TelaInicio:
    def __init__(self):
        self.fonte_titulo = pygame.font.SysFont("arial", 64, bold=True)

        centro_x = LARGURA // 2
        self.botao_jogar = Botao("JOGAR", centro_x, ALTURA // 2 - 10, 260, 55, VERDE)
        self.botao_instrucoes = Botao("INSTRUÇÕES", centro_x, ALTURA // 2 + 65, 260, 55, AZUL)
        self.botao_sair = Botao("SAIR", centro_x, ALTURA // 2 + 140, 260, 55, VERMELHO)

    def desenhar(self, tela, fundo):
        tela.blit(fundo, (0, 0))

        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 165))
        tela.blit(overlay, (0, 0))

        titulo = self.fonte_titulo.render(TITULO_JANELA.upper(), True, AMARELO)
        tela.blit(titulo, titulo.get_rect(center=(LARGURA // 2, ALTURA // 2 - 140)))

        self.botao_jogar.desenhar(tela)
        self.botao_instrucoes.desenhar(tela)
        self.botao_sair.desenhar(tela)

    def tratar_clique(self, pos_mouse):
        if self.botao_jogar.foi_clicado(pos_mouse):
            return "JOGAR"
        if self.botao_instrucoes.foi_clicado(pos_mouse):
            return "INSTRUCOES"
        if self.botao_sair.foi_clicado(pos_mouse):
            return "SAIR"
        return None

class TelaFim:
    def __init__(self):
        self.fonte_titulo = pygame.font.SysFont("arial", 58, bold=True)
        self.fonte_stats = pygame.font.SysFont("arial", 26)

        self.botao_voltar = Botao(
            "VOLTAR AO MENU",
            LARGURA // 2,
            ALTURA - 110,
            300,
            60,
            AZUL,
        )

    def desenhar(self, tela, fundo, estatisticas):
        tela.blit(fundo, (0, 0))

        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((15, 10, 10, 195))
        tela.blit(overlay, (0, 0))

        titulo = self.fonte_titulo.render("FIM DE JOGO", True, VERMELHO)
        tela.blit(titulo, titulo.get_rect(center=(LARGURA // 2, 110)))

        painel = pygame.Rect(0, 0, 480, 280)
        painel.center = (LARGURA // 2, ALTURA // 2 - 10)
        pygame.draw.rect(tela, (30, 35, 30), painel, border_radius=12)
        pygame.draw.rect(tela, AMARELO, painel, width=2, border_radius=12)

        y_atual = painel.top + 35
        for nome_stat, valor_stat in estatisticas.items():
            texto_linha = self.fonte_stats.render(f"{nome_stat}: {valor_stat}", True, (240, 240, 240))
            tela.blit(texto_linha, texto_linha.get_rect(center=(LARGURA // 2, y_atual)))
            y_atual += 48

        self.botao_voltar.desenhar(tela)

    def tratar_clique(self, pos_mouse):
        if self.botao_voltar.foi_clicado(pos_mouse):
            return "MENU"
        return None
