import pygame
import sys
import random

pygame.init()

# Tela
largura, altura = 800, 800
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Pulando Alto - Versão 2")

# Cores
branco = (255, 255, 255)
preto = (0, 0, 0)
azul = (0, 0, 255)
verde = (0, 255, 0)
amarelo = (255, 255, 0)

# Fonte
fonte_titulo = pygame.font.Font(None, 72)
fonte_texto = pygame.font.Font(None, 36)

# Jogador (agora é uma bola)
jogador_x = 200
jogador_y = 500
raio = 20
gravidade = 0.3
velocidade_y = 0
forca_pulo = -20  # Pulo mais alto

# Jogo
score = 0
chances = 3
game_state = 'start'
level = 0
plataformas = []

# Níveis
niveis = [
    {'checkpoint_y': 350, 'finish_y': -100, 'num_platforms': 10},
    {'checkpoint_y': 250, 'finish_y': -250, 'num_platforms': 15},
    {'checkpoint_y': 150, 'finish_y': -400, 'num_platforms': 20}
]

# Posição inicial
posicao_inicial_x = 200
posicao_inicial_y = 500

def criar_plataformas():
    global plataformas
    plataformas = []
    plataformas.append(pygame.Rect(posicao_inicial_x, posicao_inicial_y + raio, 100, 10))
    for i in range(niveis[level]['num_platforms']):
        x = random.randint(0, largura - 100)
        y = 550 - i * 80
        plataformas.append(pygame.Rect(x, y, 100, 10))

def reiniciar_jogo():
    global score, chances, game_state, level, jogador_x, jogador_y, velocidade_y
    score = 0
    chances = 3
    level = 0
    jogador_x = posicao_inicial_x
    jogador_y = posicao_inicial_y
    velocidade_y = 0
    criar_plataformas()
    game_state = 'playing'

clock = pygame.time.Clock()

while True:
    tela.fill(branco)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if evento.type == pygame.KEYDOWN:
            if game_state != 'playing':
                reiniciar_jogo()

    if game_state == 'playing':
        # Movimento
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            jogador_x -= 5
        if teclas[pygame.K_RIGHT]:
            jogador_x += 5

        # Gravidade
        velocidade_y += gravidade
        jogador_y += velocidade_y

        # Colisão
        bola_rect = pygame.Rect(jogador_x - raio, jogador_y - raio, raio * 2, raio * 2)
        if velocidade_y > 0:
            for plataforma in plataformas:
                if bola_rect.colliderect(plataforma) and jogador_y + raio <= plataforma.bottom + 10:
                    velocidade_y = forca_pulo

        # Câmera subindo
        if jogador_y < altura // 3:
            jogador_y = altura // 3
            for plataforma in plataformas:
                plataforma.y += abs(velocidade_y)
            score += int(abs(velocidade_y))

        # Plataformas reaparecendo
        for plataforma in plataformas:
            if plataforma.y > altura:
                plataforma.x = random.randint(0, largura - 100)
                plataforma.y = random.randint(-100, 0)

        # Checkpoint
        if jogador_y < niveis[level]['checkpoint_y']:
            posicao_inicial_y = niveis[level]['checkpoint_y']

        # Vitória de nível
        if jogador_y < niveis[level]['finish_y']:
            level += 1
            if level < len(niveis):
                posicao_inicial_y = 500
                jogador_y = posicao_inicial_y
                criar_plataformas()
            else:
                game_state = 'win'

        # Cair da tela
        if jogador_y > altura:
            chances -= 1
            if chances == 0:
                game_state = 'game_over'
            else:
                jogador_x = posicao_inicial_x
                jogador_y = posicao_inicial_y
                velocidade_y = 0

        # Desenhar bola
        pygame.draw.circle(tela, azul, (int(jogador_x), int(jogador_y)), raio)

        # Plataformas
        for plataforma in plataformas:
            pygame.draw.rect(tela, verde, plataforma)

        # Linha de chegada
        finish_y = niveis[level]['finish_y']
        pygame.draw.line(tela, amarelo, (0, finish_y), (largura, finish_y), 5)

        # HUD
        score_texto = fonte_texto.render(f"Pontuação: {score}", True, preto)
        chances_texto = fonte_texto.render(f"Chances: {chances}", True, preto)
        nivel_texto = fonte_texto.render(f"Nível: {level + 1}", True, preto)

        tela.blit(score_texto, (10, 10))
        tela.blit(chances_texto, (largura - chances_texto.get_width() - 10, 10))
        tela.blit(nivel_texto, (10, 50))

    elif game_state == 'start':
        texto_titulo = fonte_titulo.render("Pulando Alto - Bola", True, preto)
        texto_instrucao = fonte_texto.render("Pressione qualquer tecla para começar", True, preto)
        tela.blit(texto_titulo, (largura // 2 - texto_titulo.get_width() // 2, altura // 2 - 50))
        tela.blit(texto_instrucao, (largura // 2 - texto_instrucao.get_width() // 2, altura // 2))

    elif game_state == 'game_over':
        texto_fim = fonte_titulo.render("Fim de Jogo!", True, preto)
        texto_pontuacao = fonte_texto.render(f"Sua pontuação final: {score}", True, preto)
        texto_reiniciar = fonte_texto.render("Pressione qualquer tecla para reiniciar", True, preto)
        tela.blit(texto_fim, (largura // 2 - texto_fim.get_width() // 2, altura // 2 - 70))
        tela.blit(texto_pontuacao, (largura // 2 - texto_pontuacao.get_width() // 2, altura // 2 - 20))
        tela.blit(texto_reiniciar, (largura // 2 - texto_reiniciar.get_width() // 2, altura // 2 + 30))

    elif game_state == 'win':
        texto_win = fonte_titulo.render("VOCÊ VENCEU!", True, preto)
        texto_pontuacao = fonte_texto.render(f"Pontuação total: {score}", True, preto)
        texto_reiniciar = fonte_texto.render("Pressione qualquer tecla para jogar novamente", True, preto)
        tela.blit(texto_win, (largura // 2 - texto_win.get_width() // 2, altura // 2 - 70))
        tela.blit(texto_pontuacao, (largura // 2 - texto_pontuacao.get_width() // 2, altura // 2 - 20))
        tela.blit(texto_reiniciar, (largura // 2 - texto_reiniciar.get_width() // 2, altura // 2 + 30))

    pygame.display.flip()
    clock.tick(60)
