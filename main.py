import pygame
import time
from constantes import *
from classes.personagem import Personagem
from classes.hud import HUD
from classes.telas import TelaInicio, TelaFim, TelaLore, TelaInstrucoes
from utils.hordas import *
from utils.colisoes import *
from musica import TrilhaDinamica

pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()
trilha = TrilhaDinamica()

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption(TITULO_JANELA)

relogio = pygame.time.Clock()
tela_rect = tela.get_rect()

# Carrega e ajusta o tamanho do mapa ao tamanho da tela
mapa_original = pygame.image.load(SPRITE_MAPA).convert()
mapa_fundo = pygame.transform.scale(mapa_original, (LARGURA, ALTURA))

# Deixando um pouco mais escuro o mapa e os personagens
mapa_noite = mapa_fundo.copy()
mapa_noite.fill((115, 125, 155), special_flags=pygame.BLEND_RGB_MULT)
filtro_noite = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
filtro_noite.fill((5, 10, 28, 75))

tela_lore = TelaLore()
tela_instrucoes = TelaInstrucoes()
tela_inicio = TelaInicio()
tela_fim = TelaFim()

# Dicionário de estatísticas
estatisticas = {
    "Tempo sobrevivido": "0 s",
    "Hordas eliminadas": 0,
    "Inimigos abatidos": 0,
    "Coletáveis pegos": 0,
    "Pontuação final": 0,
}


# Cria e reinicia todos os objetos do jogo para uma nova partida
def iniciar_nova_partida():
    ovelha = Personagem(
        VELOCIDADE_JOGADOR,
        VIDA_JOGADOR,
        LARGURA / 2,
        ALTURA / 2,
        SPRITE_OVELHA,
    )
    hud = HUD(ovelha)

    grupo_jogador = pygame.sprite.GroupSingle(ovelha)
    tiros = pygame.sprite.Group()
    inimigos = pygame.sprite.Group()
    coletaveis = pygame.sprite.Group()

    coletados = {
        "vida": 0,
        "folego": 0,
        "municao": 0,
    }

    # Zera as estatísticas para a nova rodada
    estatisticas["Inimigos abatidos"] = 0
    estatisticas["Tempo sobrevivido"] = "0s"
    estatisticas["Pontuação final"] = 0
    estatisticas["Hordas eliminadas"] = 0
    estatisticas["Coletáveis pegos"] = 0

    return (
        ovelha,
        hud,
        grupo_jogador,
        tiros,
        inimigos,
        coletaveis,
        coletados,
        0.0,  # tempo_invencivel
        1.0,  # tempo_de_espera_horda
    )


# Defino o estado inicial do jogo, para começar na tela da história
estado = "LORE"
# Essa variável serve para impedir o bug do click inicial
pode_atirar = False
pygame.mouse.set_visible(True)

# Inicializa as variáveis da partida
(
    ovelha,
    hud,
    grupo_jogador,
    tiros,
    inimigos,
    coletaveis,
    coletados,
    tempo_invencivel,
    tempo_de_espera_horda,
) = iniciar_nova_partida()

rodando = True

numero_da_horda = 1
abates = 0
coletaveis_coletados = 0

while rodando:
    dt = relogio.tick(FPS) / 1000.0

    # --- EVENTOS ---
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        # Tela da história
        if estado == "LORE":
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                estado = "MENU"

        # Tela de início
        elif estado == "MENU":
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                acao = tela_inicio.tratar_clique(evento.pos)
                if acao == "JOGAR":
                    (
                        ovelha,
                        hud,
                        grupo_jogador,
                        tiros,
                        inimigos,
                        coletaveis,
                        coletados,
                        tempo_invencivel,
                        tempo_de_espera_horda,
                    ) = iniciar_nova_partida()
                    numero_da_horda = 1
                    abates = 0
                    coletaveis_coletados = 0
                    estado = "JOGANDO"
                    trilha.iniciar(ovelha.vida)
                    pode_atirar = False
                    inicio = time.perf_counter()  # Início da contagem
                    pygame.mouse.set_visible(False)
                elif acao == "INSTRUCOES":
                    estado = "INSTRUCOES"
                elif acao == "SAIR":
                    rodando = False

        # Tela de instruções
        elif estado == "INSTRUCOES":
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                estado = "MENU"

        # Tela do jogo
        elif estado == "JOGANDO":
            if evento.type == pygame.MOUSEBUTTONUP and evento.button == 1:
                pode_atirar = True
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    ovelha.recarga()

        # Tela do final
        elif estado == "GAME_OVER":
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                acao = tela_fim.tratar_clique(evento.pos)
                if acao == "MENU":
                    estado = "MENU"
                    pygame.mouse.set_visible(True)

    if estado == "LORE":
        tela_lore.desenhar(tela, mapa_fundo)

    elif estado == "MENU":
        tela_inicio.desenhar(tela, mapa_fundo)

    elif estado == "INSTRUCOES":
        tela_instrucoes.desenhar(tela, mapa_fundo)

    elif estado == "JOGANDO":
        # Ação de atirar (botão esquerdo do mouse)
        if pygame.mouse.get_pressed()[0] and pode_atirar:
            ovelha.atirar(tiros)

        # Atualiza o cronômetro de invencibilidade
        if tempo_invencivel > 0:
            tempo_invencivel -= dt

        # Iniciar a Horda
        tempo_de_espera_horda, numero_da_horda = iniciar_horda(
            inimigos, tempo_de_espera_horda, dt, numero_da_horda
        )

        # Atualiza os objetos
        grupo_jogador.update(dt, tela_rect)
        tiros.update(dt, tela_rect)
        inimigos.update(dt, ovelha.rect.center)

        # Verifica as colisões
        abateu = verificar_tiros_inimigos(tiros, inimigos, coletaveis)
        if abateu == 1:
            abates += 1
        tempo_invencivel = verificar_dano_jogador(ovelha, inimigos, tempo_invencivel)
        coletou = verificar_coleta(ovelha, coletaveis, coletados)
        if coletou == 1:
            coletaveis_coletados += 1

        trilha.atualizar(ovelha.vida, dt)

        # Desenha tudo na tela
        tela.blit(mapa_noite, (0, 0))
        tiros.draw(tela)
        ovelha.desenho_mira(tela)
        inimigos.draw(tela)
        coletaveis.draw(tela)
        grupo_jogador.draw(tela)
        tela.blit(filtro_noite, (0, 0))
        hud.desenhar(tela)

        # Verifica se o jogador foi eliminado e espera a animação de morte terminar
        if ovelha.morto and ovelha.frame_atual >= len(ovelha.animacoes["morrendo"]) - 1:
            estado = "GAME_OVER"
            trilha.parar()
            pygame.mouse.set_visible(True)
            fim = time.perf_counter()  # Fim da contagem de tempo do jogo

    elif estado == "GAME_OVER":
        estatisticas["Inimigos abatidos"] = abates
        estatisticas["Tempo sobrevivido"] = str(round(fim - inicio, 2)) + " s"
        estatisticas["Pontuação final"] = abates * coletaveis_coletados * int(fim - inicio)
        estatisticas["Hordas eliminadas"] = max(0, numero_da_horda - 2)
        estatisticas["Coletáveis pegos"] = coletaveis_coletados

        tela_fim.desenhar(tela, mapa_fundo, estatisticas)

    # Atualiza a tela
    pygame.display.flip()

trilha.parar()
pygame.quit()