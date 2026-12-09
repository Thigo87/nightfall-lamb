import pygame
from constantes import *

class ColetavelVida(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.tipo = "vida"
        img = pygame.image.load(SPRITE_COLETAVEL_VIDA).convert_alpha()
        self.image = pygame.transform.scale(img, TAMANHO_COLETAVEL)
        self.rect = self.image.get_frect(center=(x, y))

    def aplicar_efeito(self, ovelha):
        ovelha.atualizar_vida(CURA_COLETAVEL_VIDA)
        ovelha.coletar_item(self.tipo)

class ColetavelFolego(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.tipo = "folego"
        img = pygame.image.load(SPRITE_COLETAVEL_FOLEGO).convert_alpha()
        self.image = pygame.transform.scale(img, TAMANHO_COLETAVEL)
        self.rect = self.image.get_frect(center=(x, y))

    def aplicar_efeito(self, ovelha):
        ovelha.folego = ovelha.folego_maximo
        ovelha.exausto = False
        ovelha.coletar_item(self.tipo)


class ColetavelMunicao(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.tipo = "municao"
        img = pygame.image.load(SPRITE_COLETAVEL_MUNICAO).convert_alpha()
        self.image = pygame.transform.scale(img, TAMANHO_COLETAVEL)
        self.rect = self.image.get_frect(center=(x, y))

    def aplicar_efeito(self, ovelha):
        ovelha.municao_inventario += 10
        ovelha.recarregando = False
        ovelha.coletar_item(self.tipo)