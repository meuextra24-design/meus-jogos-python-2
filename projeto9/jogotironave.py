import pygame
import sys
import random

# Inicializa o Pygame
pygame.init()

# --- Configurações da tela ---
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Jogo da Nave Espacial")

# --- Cores ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# --- Fontes ---
font_title = pygame.font.SysFont("arial", 72)
font_menu = pygame.font.SysFont("arial", 36)
font_ui = pygame.font.SysFont("arial", 24)

# --- Classes (Sprites) para o jogo ---
# Usar classes é a melhor forma de organizar objetos como a nave, tiros e inimigos.

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface([50, 50])
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.centerx = screen_width // 2
        self.rect.bottom = screen_height - 10
        self.speed = 5
        self.lives = 3

    def update(self):
        # Lógica de movimento da nave
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        
        # Limita a nave à tela
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > screen_width:
            self.rect.right = screen_width

    def shoot(self):
        # Lógica para criar um tiro
        bullet = Bullet(self.rect.centerx, self.rect.top)
        all_sprites.add(bullet)
        bullets.add(bullet)

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface([40, 40])
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.x = random.randrange(screen_width - self.rect.width)
        self.rect.y = random.randrange(-100, -40)
        self.speedy = random.randrange(1, 8)

    def update(self):
        # Lógica de movimento do inimigo
        self.rect.y += self.speedy
        if self.rect.top > screen_height:
            self.rect.x = random.randrange(screen_width - self.rect.width)
            self.rect.y = random.randrange(-100, -40)
            self.speedy = random.randrange(1, 8)

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface([10, 20])
        self.image.fill(GREEN)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speedy = -10

    def update(self):
        # Lógica de movimento do tiro
        self.rect.y += self.speedy
        if self.rect.bottom < 0:
            self.kill() # Remove o tiro da tela quando ele sai

# --- Funções de UI (Interface do Usuário) ---
def draw_text(text, font, color, surface, x, y):
    text_obj = font.render(text, True, color)
    text_rect = text_obj.get_rect()
    text_rect.center = (x, y)
    surface.blit(text_obj, text_rect)

def show_start_screen():
    screen.fill(BLACK)
    draw_text("Nave Espacial", font_title, WHITE, screen, screen_width // 2, screen_height // 3)
    draw_text("Pressione qualquer tecla para começar", font_menu, WHITE, screen, screen_width // 2, screen_height // 2)
    pygame.display.flip()
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYUP:
                waiting = False

def show_game_over_screen():
    screen.fill(BLACK)
    draw_text("FIM DE JOGO", font_title, WHITE, screen, screen_width // 2, screen_height // 3)
    draw_text(f"Pontuação Final: {score}", font_menu, WHITE, screen, screen_width // 2, screen_height // 2)
    draw_text("Pressione qualquer tecla para jogar novamente", font_menu, WHITE, screen, screen_width // 2, screen_height * 2/3)
    pygame.display.flip()
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYUP:
                waiting = False

# --- Configuração dos Sprites ---
all_sprites = pygame.sprite.Group()
enemies = pygame.sprite.Group()
bullets = pygame.sprite.Group()
player = Player()

# --- Variáveis do Jogo ---
score = 0
game_state = "menu"
clock = pygame.time.Clock()

# --- Loop Principal ---
running = True
while running:
    # --- Gerenciamento dos estados do jogo ---
    if game_state == "menu":
        show_start_screen()
        game_state = "playing"
        
        # Resetar o jogo para começar
        all_sprites.empty()
        enemies.empty()
        bullets.empty()
        score = 0
        
        player = Player()
        all_sprites.add(player)
        for i in range(8):
            enemy = Enemy()
            all_sprites.add(enemy)
            enemies.add(enemy)

    elif game_state == "playing":
        # --- Lógica de Eventos ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    player.shoot()

        # --- Lógica do Jogo ---
        all_sprites.update()
        
        # Colisão entre tiros e inimigos
        hits = pygame.sprite.groupcollide(enemies, bullets, True, True)
        for hit in hits:
            score += 10
            enemy = Enemy()
            all_sprites.add(enemy)
            enemies.add(enemy)
        
        # Colisão entre a nave e inimigos
        hits = pygame.sprite.spritecollide(player, enemies, True)
        if hits:
            player.lives -= 1
            if player.lives <= 0:
                game_state = "game_over"
                # O loop de game over será executado na próxima iteração
            else:
                for hit in hits:
                    enemy = Enemy()
                    all_sprites.add(enemy)
                    enemies.add(enemy)

        # --- Desenho ---
        screen.fill(BLACK)
        all_sprites.draw(screen)
        
        # Desenha a pontuação e as vidas
        draw_text(f"Pontos: {score}", font_ui, WHITE, screen, 70, 20)
        draw_text(f"Vidas: {player.lives}", font_ui, WHITE, screen, screen_width - 70, 20)
        
        # Atualiza a tela
        pygame.display.flip()
        
    elif game_state == "game_over":
        show_game_over_screen()
        game_state = "menu" # Retorna ao menu após a tela de game over

    # Controla a velocidade do jogo (FPS)
    clock.tick(60)

pygame.quit()
sys.exit()