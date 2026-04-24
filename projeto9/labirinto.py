import pygame

# Inicialização do Pygame
pygame.init()

# Configurações da Tela
LARGURA, ALTURA = 600, 400
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Meu Jogo de Labirinto")

# Cores (RGB)
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
AZUL = (0, 0, 255)
VERDE = (0, 255, 0)

# Configurações do Jogador
tamanho_bloco = 40
player_pos = [40, 40]
velocidade = 6

# Definição do Labirinto (1 = Parede, 0 = Caminho, 2 = Saída)
# Cada número representa um bloco de 40x40 pixels
mapa = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0,0, 0,0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1,1],
    [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 1],
    [1, 1, 1,1, 1, 1,1, 1, 0, 0, 1, 1, 0, 0, 0,1],
    [1, 2, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0,1, 0, 0,0,1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

def desenhar_labirinto():
    for linha in range(len(mapa)):
        for coluna in range(len(mapa[linha])):
            x = coluna * tamanho_bloco
            y = linha * tamanho_bloco
            if mapa[linha][coluna] == 1:
                pygame.draw.rect(tela, PRETO, (x, y, tamanho_bloco, tamanho_bloco))
            elif mapa[linha][coluna] == 2:
                pygame.draw.rect(tela, VERDE, (x, y, tamanho_bloco, tamanho_bloco))

# Loop Principal do Jogo
rodando = True
while rodando:
    pygame.time.delay(30)
    tela.fill(BRANCO)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    # Captura Teclas
    teclas = pygame.key.get_pressed()
    nova_x, nova_y = player_pos[0], player_pos[1]

    if teclas[pygame.K_LEFT]: nova_x -= velocidade
    if teclas[pygame.K_RIGHT]: nova_x += velocidade
    if teclas[pygame.K_UP]: nova_y -= velocidade
    if teclas[pygame.K_DOWN]: nova_y += velocidade

    # Detecção de Colisão Simples (Centro do jogador)
    col = int(nova_x // tamanho_bloco)
    lin = int(nova_y // tamanho_bloco)

    if mapa[lin][col] != 1:
        player_pos[0], player_pos[1] = nova_x, nova_y
        
    # Verificar se venceu
    if mapa[lin][col] == 2:
        print("Você Venceu!")
        rodando = False

    desenhar_labirinto()
    pygame.draw.rect(tela, AZUL, (player_pos[0], player_pos[1], 20, 20)) # Desenha Jogador
    
    pygame.display.update()

pygame.quit()