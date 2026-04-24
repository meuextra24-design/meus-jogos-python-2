import pygame
import random
import sys

# Inicialização
pygame.init()
LARGURA_TELA = 800
ALTURA_TELA = 600
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("Fly Bird")

# Cores
AZUL = (135, 206, 250)
VERDE = (0, 200, 0)
AMARELO = (255, 255, 0)
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)

# Fonte
fonte = pygame.font.SysFont(None, 48)
fonte_pequena = pygame.font.SysFont(None, 32)

# Pássaro
raio_passaro = 20
x_passaro = 150
y_passaro = ALTURA_TELA // 2
gravidade = 0.5
velocidade = 0
pulo = -10

# Cano
largura_cano = 80
espaco_entre_pipes = 200
velocidade_cano = 4
canos = []

# Vidas
vidas = 3

def criar_cano():
    altura_topo = random.randint(100, 400)
    return {'x': LARGURA_TELA, 'topo': altura_topo, 'pontuado': False}

def desenhar_passaro():
    pygame.draw.circle(tela, AMARELO, (x_passaro, int(y_passaro)), raio_passaro)

def desenhar_canos():
    for cano in canos:
        pygame.draw.rect(tela, VERDE, (cano['x'], 0, largura_cano, cano['topo']))
        pygame.draw.rect(tela, VERDE, (cano['x'], cano['topo'] + espaco_entre_pipes, largura_cano, ALTURA_TELA))

def detectar_colisao():
    for cano in canos:
        if x_passaro + raio_passaro > cano['x'] and x_passaro - raio_passaro < cano['x'] + largura_cano:
            if y_passaro - raio_passaro < cano['topo'] or y_passaro + raio_passaro > cano['topo'] + espaco_entre_pipes:
                return True
    if y_passaro - raio_passaro <= 0 or y_passaro + raio_passaro >= ALTURA_TELA:
        return True
    return False

def mostrar_texto(texto, tamanho, cor, y_pos):
    if tamanho == "grande":
        txt = fonte.render(texto, True, cor)
    else:
        txt = fonte_pequena.render(texto, True, cor)
    tela.blit(txt, (LARGURA_TELA // 2 - txt.get_width() // 2, y_pos))

def tela_inicial():
    tela.fill(AZUL)
    mostrar_texto("Fly Bird", "grande", BRANCO, 200)
    mostrar_texto("Pressione ESPAÇO para começar", "pequeno", BRANCO, 300)
    mostrar_texto("Você tem 3 chances", "pequeno", BRANCO, 340)
    pygame.display.update()

    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    esperando = False

# Jogo
clock = pygame.time.Clock()

# Tela inicial
tela_inicial()

pontuacao = 0
contador_frames = 0
vidas = 3
jogando = True

while jogando:
    clock.tick(60)
    tela.fill(AZUL)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                velocidade = pulo

    # Atualiza a posição do pássaro
    velocidade += gravidade
    y_passaro += velocidade

    # Cria novos canos
    if contador_frames % 90 == 0:
        canos.append(criar_cano())

    # Move os canos
    for cano in canos:
        cano['x'] -= velocidade_cano

    # Remove canos fora da tela
    canos = [cano for cano in canos if cano['x'] + largura_cano > 0]

    # Verifica colisão
    if detectar_colisao():
        vidas -= 1
        if vidas == 0:
            texto = fonte.render("Game Over", True, VERMELHO)
            tela.blit(texto, (LARGURA_TELA // 2 - texto.get_width() // 2, ALTURA_TELA // 2))
            pygame.display.update()
            pygame.time.wait(3000)
            pygame.quit()
            sys.exit()
        else:
            # Reinicia após perda de vida
            y_passaro = ALTURA_TELA // 2
            velocidade = 0
            canos = []
            contador_frames = 0
            pygame.time.wait(1000)

    # Atualiza pontuação corretamente
    for cano in canos:
        if not cano['pontuado'] and cano['x'] + largura_cano < x_passaro:
            pontuacao += 1
            cano['pontuado'] = True

    desenhar_passaro()
    desenhar_canos()

    texto_pontos = fonte_pequena.render(f"Pontos: {pontuacao}", True, BRANCO)
    texto_vidas = fonte_pequena.render(f"Vidas: {vidas}", True, BRANCO)
    tela.blit(texto_pontos, (10, 10))
    tela.blit(texto_vidas, (10, 40))

    pygame.display.update()
    contador_frames += 1
