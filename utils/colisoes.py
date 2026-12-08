from constantes import TEMPO_INVENCIVEL

def verificar_tiros_inimigos(tiros, inimigos):
    for tiro in tiros:
        if tiro.estado == "voando":
            for inimigo in inimigos:
                if tiro.rect.colliderect(inimigo.rect):
                    tiro.impacto()
                    inimigo.receber_dano(tiro.dano)
                    break


def verificar_dano_jogador(ovelha, inimigos, tempo_invencivel):
    if tempo_invencivel > 0:
        return tempo_invencivel

    for inimigo in inimigos:
        if ovelha.rect.colliderect(inimigo.rect):
            ovelha.atualizar_vida(-inimigo.dano)
            return TEMPO_INVENCIVEL

    return 0