import pygame
import os 

# 1. INICIALIZAÇÃO DO PYGAME
pygame.init()

# --- CONFIGURAÇÕES DA TELA ---
LARGURA = 800
ALTURA = 600
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Meu Jogo com Personagem")

# --- CORES ---
PRETO = (0, 0, 0)
VERMELHO = (255, 0, 0)

# --- VARIÁVEIS DO PERSONAGEM ---
personagem_x = 50
personagem_y = 50
velocidade = 5

# Variáveis para a imagem e suas dimensões (valores iniciais como fallback)
personagem_sprite = None
personagem_largura = 40 
personagem_altura = 50 

# =========================================================================
# ➡️ PARTE CRÍTICA: CARREGAMENTO DA IMAGEM
# =========================================================================
try:
    # 🌟 O código procura pelo arquivo 'personagem.png' AQUI 🌟
    # Se você salvou o cavaleiro corretamente, ele será carregado!
    personagem_sprite = pygame.image.load('personagem.png').convert_alpha()
    
    # Define as dimensões do personagem com base na imagem carregada
    personagem_largura = personagem_sprite.get_width()
    personagem_altura = personagem_sprite.get_height()

except pygame.error:
    # Esta mensagem aparece se o arquivo não for encontrado ou estiver corrompido
    print("Aviso: Não foi possível carregar 'personagem.png'. Usando um retângulo vermelho.")


# --- CONTROLE DE TEMPO (Para FPS) ---
clock = pygame.time.Clock()
FPS = 60 

# --- LOOP PRINCIPAL DO JOGO ---
rodando = True
while rodando:
    # Controla a taxa de quadros
    clock.tick(FPS) 
    
    # 2. TRATAMENTO DE EVENTOS
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    # 3. ATUALIZAÇÃO DO ESTADO (Movimentação)
    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_LEFT]:
        personagem_x -= velocidade
    if teclas[pygame.K_RIGHT]:
        personagem_x += velocidade
    if teclas[pygame.K_UP]:
        personagem_y -= velocidade
    if teclas[pygame.K_DOWN]:
        personagem_y += velocidade

    # Limitar o movimento para dentro da tela (usando as dimensões da imagem)
    if personagem_x < 0:
        personagem_x = 0
    if personagem_x > LARGURA - personagem_largura:
        personagem_x = LARGURA - personagem_largura
    if personagem_y < 0:
        personagem_y = 0
    if personagem_y > ALTURA - personagem_altura:
        personagem_y = ALTURA - personagem_altura

    # 4. DESENHO / RENDERIZAÇÃO
    
    TELA.fill(PRETO) # Limpa a tela

    # =========================================================================
    # ➡️ PARTE CRÍTICA: DESENHO DA IMAGEM
    # =========================================================================
    if personagem_sprite:
        # Desenha a imagem do cavaleiro!
        TELA.blit(personagem_sprite, (personagem_x, personagem_y))
    else:
        # Fallback: Desenha o retângulo se a imagem falhou no carregamento
        pygame.draw.rect(TELA, VERMELHO, (personagem_x, personagem_y, personagem_largura, personagem_altura))

    pygame.display.update() 

# Sai do Pygame quando o loop termina
pygame.quit()