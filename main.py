import pygame
from fighter import Fighter

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 440

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Crimson Fight")

clock = pygame.time.Clock()
FPS = 60

RED = (255, 0, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)

bg_image = pygame.image.load("Images/background_images/background/background_k.jpg").convert_alpha()

def draw_bg():
    screen.blit(bg_image, (0, 0))

def draw_health_bar(health, x, y):
    ratio = health / 100
    pygame.draw.rect(screen, WHITE, (x - 2, y - 2, 304, 34))
    pygame.draw.rect(screen, RED, (x, y, 300, 30))
    pygame.draw.rect(screen, YELLOW, (x, y, 300 * ratio, 30))

# Contrôles pour le joueur 1 (WASD + RT)
controls_p1 = {
    'left': pygame.K_q,
    'right': pygame.K_d,
    'jump': pygame.K_z,
    'attack1': pygame. K_r,
    'attack2': pygame.K_t
}

# Contrôles pour le joueur 2 (Flèches + NumPad)
controls_p2 = {
    'left': pygame.K_LEFT,
    'right': pygame.K_RIGHT,
    'jump': pygame.K_UP,
    'attack1': pygame.K_KP1,
    'attack2': pygame.K_KP2
}

# Création des combattants avec leurs contrôles respectifs
fighter_1 = Fighter(100, 290, controls_p1)
fighter_2 = Fighter(600, 290, controls_p2)

run = True
while run:
    clock.tick(FPS)

    draw_bg()

    # Afficher les barres de vie
    draw_health_bar(fighter_1.health, 20, 40)
    draw_health_bar(fighter_2.health, 480, 40)

    # Déplacer les deux combattants
    fighter_1.move(SCREEN_WIDTH, SCREEN_HEIGHT, fighter_2)
    fighter_2.move(SCREEN_WIDTH, SCREEN_HEIGHT, fighter_1)

    # Dessiner les deux combattants
    fighter_1.draw(screen)
    fighter_2.draw(screen)

    # Vérifier si un combattant a perdu
    if fighter_1.health <= 0 or fighter_2.health <= 0:
        winner = "Joueur 2" if fighter_1.health <= 0 else "Joueur 1"
        font = pygame.font.Font(None, 74)
        text = font.render(f"{winner} gagne!", True, WHITE)
        screen.blit(text, (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2))
        pygame.display.update()
        pygame.time.delay(3000)
        run = False

    # Gestion des événements
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    pygame.display.update()

pygame.quit()
