import pygame
import sys

pygame.init()

largura, altura = 640, 480
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Meu Primeiro Jogo") # Corrected capitalization for better display

branco= (225, 225, 225)
vermelho = (255, 0, 0)

jogador = pygame.draw.Circle(300, 220, 50, 50)
velocidade = 1

while True:
    tela.fill(branco)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Get the state of all keyboard buttons
    teclas = pygame.key.get_pressed()

    # Move the player based on key presses
    if teclas[pygame.K_LEFT]:
        jogador.x -= velocidade
    if teclas[pygame.K_RIGHT]:
        jogador.x += velocidade
    if teclas[pygame.K_UP]:
        jogador.y -= velocidade
    if teclas[pygame.K_DOWN]:
        jogador.y += velocidade

    # Draw the player
    pygame.draw.circle(tela, vermelho, jogador)

    # Update the display
    pygame.display.update()