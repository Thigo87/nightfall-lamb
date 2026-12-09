import pygame
from constantes import *
from classes.personagem import Personagem
from classes.hud import HUD
from classes.inimigo import Inimigo
from classes.telas import TelaInicio, TelaFim
from utils.colisoes import *

pygame.init()

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption(TITULO_JANELA)

relogio = pygame.time.Clock()
tela_rect = tela.get_rect()

# Carrega e ajusta o tamanho do mapa ao tamanho da tela
mapa_original = pygame.image.load(SPRITE_MAPA).convert()
mapa_fundo = pygame.transform.scale(mapa_original, (LARGURA, ALTURA))

# Instancia as telas de interface
tela_inicio = TelaInicio()
tela_fim = TelaFim()

# Dicionário de estatísticas (preencher depois)
estatisticas = {
    "Inimigos abatidos": 0,
    "Tempo sobrevivido": "0s",
    "Pontuação final": 0,
    "Coletáveis pegos": 0,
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

    # Teste com 5 inimigos (Apagar este trecho quando o spawn oficial entrar ,e colocar a mecanica no estado 'JOGANDO' no bloco da linha 151)
    for x, y, drop in [(100, 100, "vida"), (900, 100, "folego"), (900, 600, "municao"), (200, 300, "vida"), (100, 0, "municao")]:
        inimigo = Inimigo(
            x,
            y,
            VIDA_INIMIGO,
            VELOCIDADE_INIMIGO,
            DANO_INIMIGO,
            TAMANHO_INIMIGO,
            COR_INIMIGO,
            drop,
        )
        inimigos.add(inimigo)

    coletados = {
        "vida": 0,
        "folego": 0,
        "municao": 0,
    }

    # Zera as estatísticas para a nova rodada
    estatisticas["Inimigos abatidos"] = 0
    estatisticas["Tempo sobrevivido"] = "0s"
    estatisticas["Pontuação final"] = 0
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
    )


# Estado inicial do jogo ("MENU", "JOGANDO" ou "GAME_OVER")
estado = "MENU"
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
) = iniciar_nova_partida()

rodando = True
while rodando:
    dt = relogio.tick(FPS) / 1000.0

    # --- EVENTOS ---
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        # Cliques na tela inicial
        if estado == "MENU":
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
                    ) = iniciar_nova_partida()
                    estado = "JOGANDO"
                    pygame.mouse.set_visible(False)
                elif acao == "SAIR":
                    rodando = False

        # Teclas durante a partida
        elif estado == "JOGANDO":
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    ovelha.recarga()

        # Cliques na tela de fim de jogo
        elif estado == "GAME_OVER":
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                acao = tela_fim.tratar_clique(evento.pos)
                if acao == "MENU":
                    estado = "MENU"
                    pygame.mouse.set_visible(True)

    # --- ATUALIZAÇÃO E DESENHO POR ESTADO ---
    if estado == "MENU":
        tela_inicio.desenhar(tela, mapa_fundo)

    elif estado == "JOGANDO":
        # Ação de atirar (botão esquerdo do mouse)
        if pygame.mouse.get_pressed()[0]:
            ovelha.atirar(tiros)

        # Atualiza o cronômetro de invencibilidade
        if tempo_invencivel > 0:
            tempo_invencivel -= dt

        # Atualiza os objetos
        grupo_jogador.update(dt, tela_rect)
        tiros.update(dt, tela_rect)
        inimigos.update(dt, ovelha.rect.center)

        # Verifica as colisões
        verificar_tiros_inimigos(tiros, inimigos, coletaveis)
        tempo_invencivel = verificar_dano_jogador(ovelha, inimigos, tempo_invencivel)
        verificar_coleta(ovelha, coletaveis, coletados)

        # Desenha tudo na tela
        tela.blit(mapa_fundo, (0, 0))
        grupo_jogador.draw(tela)
        tiros.draw(tela)
        ovelha.desenho_mira(tela)
        inimigos.draw(tela)
        coletaveis.draw(tela)
        hud.desenhar(tela)

        # Verifica se o jogador foi eliminado e espera a animação de morte terminar
        if ovelha.morto and ovelha.frame_atual >= len(ovelha.animacoes["morrendo"]) - 1:
            estado = "GAME_OVER"
            pygame.mouse.set_visible(True)

    elif estado == "GAME_OVER":
        tela_fim.desenhar(tela, mapa_fundo, estatisticas)

    # Atualiza a tela
    pygame.display.flip()

pygame.quit()
