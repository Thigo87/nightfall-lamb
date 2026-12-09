from constantes import *
from classes.coletavel import ColetavelVida, ColetavelFolego, ColetavelMunicao

def verificar_tiros_inimigos(tiros, inimigos, coletaveis):
    abates = 0
    for tiro in tiros:
        if tiro.estado == "voando":
            for inimigo in inimigos:
                if tiro.rect.colliderect(inimigo.rect):
                    tiro.impacto()
                    morreu = inimigo.receber_dano(tiro.dano)

                    if morreu:
                        x = inimigo.rect.centerx
                        y = inimigo.rect.centery

                        if inimigo.item_drop == "vida":
                            item = ColetavelVida(x, y)
                        elif inimigo.item_drop == "folego":
                            item = ColetavelFolego(x, y)
                        elif inimigo.item_drop == "municao":
                            item = ColetavelMunicao(x, y)

                        coletaveis.add(item)
                        abates += 1
                    return abates


def verificar_dano_jogador(ovelha, inimigos, tempo_invencivel):
    if tempo_invencivel > 0:
        return tempo_invencivel

    for inimigo in inimigos:
        if ovelha.rect.colliderect(inimigo.rect):
            ovelha.atualizar_vida(-inimigo.dano)
            return TEMPO_INVENCIVEL

    return 0


def verificar_coleta(ovelha, coletaveis, coletados):
    coletou = 0
    for item in coletaveis:
        if ovelha.rect.colliderect(item.rect):
            item.aplicar_efeito(ovelha)
            coletados[item.tipo] += 1
            item.kill()
            coletou += 1
    return coletou