import pygame
from constantes import *


class Botao:
    # Cria e desenha o botão, e verifica seus cliques
    def __init__(self, texto, x, y, largura, altura, cor):
        self.texto = texto        
        # Cria o retângulo do botão e posiciona o centro dele nas coordenadas (x, y)
        self.rect = pygame.Rect(0, 0, largura, altura)
        self.rect.center = (x, y)
        self.cor = cor
        self.fonte = pygame.font.SysFont("arial", 28, bold=True)

    def desenhar(self, tela):
        # Desenha o fundo colorido do botão com bordas arredondadas
        pygame.draw.rect(tela, self.cor, self.rect, border_radius=10)
        # Desenha uma borda branca fina ao redor do botão
        pygame.draw.rect(tela, (255, 255, 255), self.rect, width=2, border_radius=10)

        # Renderiza o texto e centraliza exatamente no meio do botão
        superficie_texto = self.fonte.render(self.texto, True, (255, 255, 255))
        rect_texto = superficie_texto.get_rect(center=self.rect.center)
        tela.blit(superficie_texto, rect_texto)

    def foi_clicado(self, pos_mouse):
        # Retorna True se a posição (x, y) do clique estiver dentro da área do botão
        return self.rect.collidepoint(pos_mouse)


class TelaInicio:
    """Tela inicial do jogo com o título e as opções de Jogar ou Sair."""

    def __init__(self):
        self.fonte_titulo = pygame.font.SysFont("arial", 64, bold=True)

        # Cria os dois botões centralizados na horizontal
        centro_x = LARGURA // 2
        self.botao_jogar = Botao("JOGAR", centro_x, ALTURA // 2 + 20, 260, 60, VERDE)
        self.botao_sair = Botao("SAIR", centro_x, ALTURA // 2 + 105, 260, 60, VERMELHO)

    def desenhar(self, tela, fundo):
        # Desenha o mapa do jogo ao fundo
        tela.blit(fundo, (0, 0))

        # Cria uma camada preta semitransparente para escurecer o mapa e destacar o menu
        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 165))
        tela.blit(overlay, (0, 0))

        # Desenha o título do jogo na parte superior
        titulo = self.fonte_titulo.render(TITULO_JANELA.upper(), True, AMARELO)
        tela.blit(titulo, titulo.get_rect(center=(LARGURA // 2, ALTURA // 2 - 120)))

        # Desenha os botões na tela
        self.botao_jogar.desenhar(tela)
        self.botao_sair.desenhar(tela)

    def tratar_clique(self, pos_mouse):
        # Verifica qual botão foi clicado e devolve a ação correspondente para o main.py
        if self.botao_jogar.foi_clicado(pos_mouse):
            return "JOGAR"
        if self.botao_sair.foi_clicado(pos_mouse):
            return "SAIR"
        return None


class TelaFim:
    """Tela de Game Over que exibe as estatísticas da partida e o botão de voltar ao menu."""

    def __init__(self):
        self.fonte_titulo = pygame.font.SysFont("arial", 58, bold=True)
        self.fonte_stats = pygame.font.SysFont("arial", 26)

        # Cria o botão na parte inferior da tela para retornar ao menu inicial
        self.botao_voltar = Botao(
            "VOLTAR AO MENU",
            LARGURA // 2,
            ALTURA - 110,
            300,
            60,
            AZUL,
        )

    def desenhar(self, tela, fundo, estatisticas):
        # Desenha o mapa do jogo ao fundo
        tela.blit(fundo, (0, 0))

        # Cria uma camada escura avermelhada semitransparente
        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((15, 10, 10, 195))
        tela.blit(overlay, (0, 0))

        # Desenha o título "FIM DE JOGO" no topo
        titulo = self.fonte_titulo.render("FIM DE JOGO", True, VERMELHO)
        tela.blit(titulo, titulo.get_rect(center=(LARGURA // 2, 110)))

        # Desenha a caixa central onde ficarão as estatísticas da partida
        painel = pygame.Rect(0, 0, 480, 280)
        painel.center = (LARGURA // 2, ALTURA // 2 - 10)
        pygame.draw.rect(tela, (30, 35, 30), painel, border_radius=12)
        pygame.draw.rect(tela, AMARELO, painel, width=2, border_radius=12)

        # Percorre o dicionário de estatísticas e desenha cada linha uma abaixo da outra
        y_atual = painel.top + 35
        for nome_stat, valor_stat in estatisticas.items():
            texto_linha = self.fonte_stats.render(f"{nome_stat}: {valor_stat}", True, (240, 240, 240))
            tela.blit(texto_linha, texto_linha.get_rect(center=(LARGURA // 2, y_atual)))
            y_atual += 48  # Espaçamento vertical entre cada linha de estatística

        # Desenha o botão de voltar ao menu
        self.botao_voltar.desenhar(tela)

    def tratar_clique(self, pos_mouse):
        # Se o jogador clicar em "VOLTAR AO MENU", avisa o main.py para mudar o estado para "MENU"
        if self.botao_voltar.foi_clicado(pos_mouse):
            return "MENU"
        return None
