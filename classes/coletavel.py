import pygame
from constantes import *

class ColetavelVida(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.tipo = "vida"
        self.image = pygame.Surface(TAMANHO_COLETAVEL)
        self.image.fill(VERDE)
        self.rect = self.image.get_frect(center=(x, y))

    def aplicar_efeito(self, ovelha):
        ovelha.atualizar_vida(CURA_COLETAVEL_VIDA)


class ColetavelFolego(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.tipo = "folego"
        self.image = pygame.Surface(TAMANHO_COLETAVEL)
        self.image.fill(AZUL)
        self.rect = self.image.get_frect(center=(x, y))

    def aplicar_efeito(self, ovelha):
        ovelha.folego = ovelha.folego_maximo
        ovelha.exausto = False


class ColetavelMunicao(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.tipo = "municao"
        self.image = pygame.Surface(TAMANHO_COLETAVEL)
        self.image.fill(AMARELO)
        self.rect = self.image.get_frect(center=(x, y))

    def aplicar_efeito(self, ovelha):
        ovelha.municao = ovelha.municao_maxima
        ovelha.recarregando = False