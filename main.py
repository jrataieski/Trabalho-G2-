import pygame
import sys
import random

# Inicializa todos os módulos integrados do PyGame
pygame.init()
pygame.mixer.init()

# Musicas
pygame.mixer.music.load("musica_inicio.mp3")
pygame.mixer.music.play(-1)
musicafase_final_tocando = False
som_bomba = pygame.mixer.Sound("sombomba.mp3")
som_comida = pygame.mixer.Sound("somcomida.mp3")

# Janela
LARGURA_TELA = 800
ALTURA_TELA = 600
TITULO = "Nyan Snake"
FPS = 6

# Fontes
fonte = pygame.font.Font(None, 30)

# Cria a janela do jogo
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption(TITULO)

# Gerencia o tempo e limita a taxa de FPS
relogio = pygame.time.Clock()

# Tamanho do personagem
tam_personagem = 50

# Posição inicial centralizada
pos_x = (LARGURA_TELA // (2 * tam_personagem)) * tam_personagem
pos_y = (ALTURA_TELA // (2 * tam_personagem)) * tam_personagem
cobra = [[pos_x, pos_y]]

velocidade = tam_personagem

# Carregamento imagens

imagem_comida = pygame.image.load("comida.png").convert_alpha()
imagem_comida.set_colorkey((255, 255, 255))
imagem_comida = pygame.transform.scale(imagem_comida, (tam_personagem, tam_personagem))

imagem_bomba = pygame.image.load("bomba.png").convert_alpha()
imagem_bomba.set_colorkey((255, 255, 255))
imagem_bomba = pygame.transform.scale(imagem_bomba, (tam_personagem, tam_personagem))

imagem_fundo = pygame.image.load("fundo.png")
imagem_fundo = pygame.transform.scale(imagem_fundo, (LARGURA_TELA, ALTURA_TELA))

imagem_inicio = pygame.image.load("inicio.png").convert_alpha()
imagem_inicio = pygame.transform.scale(imagem_inicio, (600, 200))

imagem_gameover = pygame.image.load("gameover.png").convert_alpha()
imagem_gameover = pygame.transform.scale(imagem_gameover, (400, 200))

fonte_titulo = pygame.font.Font(None, 80)
fonte_instrucao = pygame.font.Font(None, 40)

tela_inicio = True

try:
    imagem_original = pygame.image.load("personagem.png").convert_alpha()
    imagem_original.set_colorkey((255, 255, 255))
    tam_cabeca = int(tam_personagem * 2)
    imagem_personagem = pygame.transform.scale(imagem_original, (tam_cabeca, tam_cabeca))
    print("[INFO] Imagem 'personagem.png' carregada com sucesso!")

except FileNotFoundError:
    print("[Aviso] Imagem 'personagem.png' não encontrada. Usando textura alternativa...")
    tam_cabeca = tam_personagem
    imagem_personagem = pygame.Surface((tam_cabeca, tam_cabeca), pygame.SRCALPHA)
    pygame.draw.circle(imagem_personagem, (254, 240, 138), (tam_cabeca // 2, tam_cabeca // 2), tam_cabeca // 2)
    pygame.draw.circle(imagem_personagem, (15, 23, 42), (tam_cabeca // 3, tam_cabeca // 3), 4)
    pygame.draw.circle(imagem_personagem, (15, 23, 42), (2 * tam_cabeca // 3, tam_cabeca // 3), 4)
    pygame.draw.arc(imagem_personagem, (15, 23, 42),
                    (tam_cabeca // 4, tam_cabeca // 3, tam_cabeca // 2, tam_cabeca // 3), 3.14, 0, 2)

# Funcoes

def desenhar_arcoiris(superficie, x, y, tamanho, horizontal=True):
    cores = [
        (254, 0, 0),      # vermelho
        (253, 152, 0),    # laranja
        (255, 255, 0),    # amarelo
        (0, 255, 0),      # verde
        (0, 151, 255),    # azul claro
        (87, 57, 239),    # roxo
    ]
    espessura = 7.6
    for i, cor in enumerate(cores):
        if horizontal:
            pygame.draw.rect(superficie, cor, (x, y + i * espessura, tamanho, espessura))
        else:
            pygame.draw.rect(superficie, cor, (x + i * espessura, y, espessura, tamanho))

def reiniciar_cobra():
    global cobra, direcao_x, direcao_y, direcao_atual
    pos_x = (LARGURA_TELA // (2 * tam_personagem)) * tam_personagem
    pos_y = (ALTURA_TELA // (2 * tam_personagem)) * tam_personagem

    cobra = [[pos_x, pos_y]]

    direcao_x = 0
    direcao_y = 0
    direcao_atual = "direita"

def gerar_posicao_x():
    return random.randint(0, (LARGURA_TELA // tam_personagem) - 1) * tam_personagem

def gerar_posicao_y():
    return random.randint(0, (ALTURA_TELA // tam_personagem) - 1) * tam_personagem


comida_x = gerar_posicao_x()
comida_y = gerar_posicao_y()

bomba_x = gerar_posicao_x()
bomba_y = gerar_posicao_y()
bomba_visivel = False
ultimo_spawn_bomba = pygame.time.get_ticks()
intervalo_spawn_bomba = 10000  #10s

comeu = False
rodando = True

direcao_x = 0
direcao_y = 0
direcao_atual = "direita"

Pontos = 0
Vidas = 5
Fase = 1
game_over = False

# Loop

while rodando:

    if tela_inicio:
        tela.blit(imagem_fundo, (0, 0))

        tela.blit(imagem_inicio, (LARGURA_TELA // 2 - 300, 30))

        titulo = fonte_titulo.render("Nyan Snake", True, (255, 255, 255))
        tela.blit(titulo, (LARGURA_TELA // 2 - titulo.get_width() // 2, 270))


        if pygame.time.get_ticks() % 1000 < 500:
            instrucao = fonte_instrucao.render("Pressione ENTER para jogar", True, (255, 255, 0))
            tela.blit(instrucao, (LARGURA_TELA // 2 - instrucao.get_width() // 2, 370))

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    tela_inicio = False

        pygame.display.flip()
        relogio.tick(FPS)
        continue

    #WASD
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.KEYDOWN:
            if (evento.key == pygame.K_a or evento.key == pygame.K_LEFT) and direcao_x != 1:
                direcao_x = -1
                direcao_y = 0
                direcao_atual = "esquerda"

            if (evento.key == pygame.K_d or evento.key == pygame.K_RIGHT) and direcao_x != -1:
                direcao_x = 1
                direcao_y = 0
                direcao_atual = "direita"

            if (evento.key == pygame.K_w or evento.key == pygame.K_UP) and direcao_y != 1:
                direcao_y = -1
                direcao_x = 0
                direcao_atual = "cima"

            if (evento.key == pygame.K_s or evento.key == pygame.K_DOWN) and direcao_y != -1:
                direcao_y = 1
                direcao_x = 0
                direcao_atual = "baixo"

            if game_over and evento.key == pygame.K_r:
                reiniciar_cobra()
                Pontos = 0
                Vidas = 5
                Fase = 1
                FPS = 15
                bomba_visivel = False
                game_over = False
                musicafase_final_tocando = False

                pygame.mixer.music.load('musica_inicio.mp3')
                pygame.mixer.music.play(-1)


    # Movimentacao
    nova_x = cobra[0][0] + direcao_x * velocidade
    nova_y = cobra[0][1] + direcao_y * velocidade
    nova_cabeca = [nova_x, nova_y]
    cobra.insert(0, nova_cabeca)
    if not comeu:
        cobra.pop()
    else:
        comeu = False

    # Colisao com comida
    cobra_rect = pygame.Rect(cobra[0][0], cobra[0][1], tam_personagem, tam_personagem)
    comida_rect = pygame.Rect(comida_x, comida_y, tam_personagem, tam_personagem)

    if cobra_rect.colliderect(comida_rect):
        comeu = True
        Pontos += 10
        som_comida.play()

        comida_x = gerar_posicao_x()
        comida_y = gerar_posicao_y()

    # Spawn de bombas
    agora = pygame.time.get_ticks()
    if agora - ultimo_spawn_bomba >= intervalo_spawn_bomba:
        ultimo_spawn_bomba = agora
        bomba_x = gerar_posicao_x()
        bomba_y = gerar_posicao_y()
        bomba_visivel = True
        while bomba_x == comida_x and bomba_y == comida_y:
            bomba_x = gerar_posicao_x()
            bomba_y = gerar_posicao_y()

    # Colisao com bombas
    bomba_rect = pygame.Rect(bomba_x, bomba_y, tam_personagem, tam_personagem)
    if bomba_visivel and cobra_rect.colliderect(bomba_rect):
        Vidas -= 1
        som_bomba.play()
        reiniciar_cobra()
        bomba_visivel = False

    # Colisao com bordas
    if cobra[0][0] < 0 or cobra[0][0] > LARGURA_TELA - tam_personagem:
        Vidas -= 1
        som_bomba.play()
        reiniciar_cobra()

    if cobra[0][1] < 0 or cobra[0][1] > ALTURA_TELA - tam_personagem:
        Vidas -= 1
        som_bomba.play()
        reiniciar_cobra()

    # Colisao com o corpo
    if cobra[0] in cobra[1:]:
        Vidas -= 1
        som_bomba.play()
        reiniciar_cobra()

    # Sistema de fases
    if Pontos >= 100:
        Fase = "Fase Final"
        FPS = 8
        if not musicafase_final_tocando:
            musicafase_final_tocando = True
            pygame.mixer.music.stop()
            pygame.mixer.music.load("musica_fasefinal.mp3")
            pygame.mixer.music.play(-1)

    elif Pontos >= 50:
        Fase = 2
        FPS = 7
    else:
        Fase = 1
        FPS = 6

    # Morte
    if Vidas <= 0:
        game_over = True

    # GameOver
    if game_over:
        tela.blit(imagem_fundo, (0, 0))
        tela.blit(imagem_gameover, (LARGURA_TELA // 2 - 200, 150))
        texto_reiniciar = fonte.render("Pressione R para jogar novamente", True, (255, 255, 255))
        tela.blit(texto_reiniciar, (LARGURA_TELA // 2 - 160, ALTURA_TELA // 2 + 80))
        pygame.mixer.music.stop()

        pygame.display.flip()
        continue

    # Renderizaçao
    # Fundo
    tela.blit(imagem_fundo, (0, 0))
    # Fontes
    tela.blit(fonte.render(f'Pontos: {Pontos}', True, (255, 255, 255)), (10, 10))
    tela.blit(fonte.render(f'Vidas: {Vidas}', True, (255, 255, 255)), (150, 10))
    tela.blit(fonte.render(f'Fase: {Fase}', True, (255, 255, 255)), (300, 10))
    # Comida
    tela.blit(imagem_comida, (comida_x, comida_y))
    # Bomba
    if bomba_visivel:
        tela.blit(imagem_bomba, (bomba_x, bomba_y))
     # Cobra
    offset = (tam_cabeca - tam_personagem) // 2
    for i, segmento in enumerate(cobra):
        if i == 0:
            if direcao_atual == "esquerda":
                img = pygame.transform.flip(imagem_personagem, True, False)
            elif direcao_atual == "cima":
                img = pygame.transform.rotate(imagem_personagem, 90)
            elif direcao_atual == "baixo":
                img = pygame.transform.rotate(imagem_personagem, -90)
            else:
                img = imagem_personagem
            tela.blit(img, (segmento[0] - offset, segmento[1] - offset))
        else:
            horizontal = cobra[i - 1][1] == segmento[1]
            desenhar_arcoiris(tela, segmento[0], segmento[1], tam_personagem, horizontal)

    pygame.display.flip()
    relogio.tick(FPS)

pygame.quit()
sys.exit()