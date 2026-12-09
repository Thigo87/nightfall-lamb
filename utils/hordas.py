from classes.inimigo import Inimigo
from constantes import *
import random

def escolher_dificuldade(numero_da_horda):
    sorte = random.randint(1, 10)
    if numero_da_horda == 1:
        return "facil"
    elif numero_da_horda < 5:
        if sorte <= 5:
            return "facil"
        elif sorte <= 8:
            return "moderado"
        else:
            return "dificil"
    elif numero_da_horda < 10:
        if sorte <= 3:
            return "facil"
        elif sorte <= 7:
            return "moderado"
        else:
            return "dificil"
    else:
        if sorte <= 2:
            return "facil"
        elif sorte <= 5:
            return "moderado"
        else:
            return "dificil"

def criador_de_horda(dificuldade, inimigos):
    if dificuldade == "facil":
        for x, y, drop in [(100, 100, "municao"), (900, 100, "folego"), (900, 600, "municao"), (200, 300, "vida"), (100, 0, "municao")]:
            inimigo = Inimigo(
                x,
                y,
                VIDA_INIMIGO,
                VELOCIDADE_INIMIGO,
                DANO_INIMIGO,
                TAMANHO_INIMIGO,
                COR_INIMIGO,
                drop
            )
            inimigos.add(inimigo)
    elif dificuldade == "facil":
        for x, y, drop in [(100, 100, "municao"), (900, 100, "folego"), (900, 600, "municao"), (100, 600, "vida")]:
            inimigo = Inimigo(
                x,
                y,
                VIDA_INIMIGO + 15,
                VELOCIDADE_INIMIGO + 25,
                DANO_INIMIGO,
                TAMANHO_INIMIGO,
                COR_INIMIGO,
                drop
            )
            inimigos.add(inimigo)
    elif dificuldade == "dificil":
        for x, y, drop in [(100, 100, "municao"), (900, 100, "folego"), (500, 350, "municao")]:
            inimigo = Inimigo(
                x,
                y,
                VIDA_INIMIGO + 30,
                VELOCIDADE_INIMIGO + 50,
                DANO_INIMIGO + 10,
                TAMANHO_INIMIGO,
                COR_INIMIGO,
                drop
            )
            inimigos.add(inimigo)
    
def reiniciar_horda(quantidade_inimigos):
    if len(quantidade_inimigos) == 0:
        return True
    else:
        return False

def iniciar_horda(inimigos, tempo_de_espera_horda, dt, numero_da_horda):
    if reiniciar_horda(inimigos):
        if tempo_de_espera_horda > 0:
            tempo_de_espera_horda -= dt
        else:
            dificuldade = escolher_dificuldade(numero_da_horda) # Variavel que indica a dificuldade da horda
            numero_da_horda += 1
            criador_de_horda(dificuldade, inimigos)
            tempo_de_espera_horda = 1.0
            
    return tempo_de_espera_horda, numero_da_horda