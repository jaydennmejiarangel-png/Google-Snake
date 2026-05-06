import pygame

# Initialize Pygame
pygame.init()

# Game Constants
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 400
FPS = 60
GROUND_Y = 350
RED, BLUE, WHITE = (255, 0, 0), (0, 0, 255), (255, 255, 255)

# Setup Window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("2D Fighter Prototype")
clock = pygame.time.Clock()

class Fighter:
    def __init__(self, x, y, color):
        self.rect = pygame.Rect(x, y, 50, 100)
        self.color = color
        self.health = 100
        self.is_attacking = False
        self.attack_cooldown = 0

    def move(self, left_key, right_key):
        keys = pygame.key.get_pressed()
        if keys[left_key] and self.rect.left > 0:
            self.rect.x -= 5
        if keys[right_key] and self.rect.right < SCREEN_WIDTH:
            self.rect.x += 5

    def attack(self, target):
        if self.attack_cooldown == 0:
            self.is_attacking = True
            # Hit detection: Check if rectangles overlap when attacking
            attack_rect = pygame.Rect(self.rect.centerx, self.rect.y, 60, 50)
            if attack_rect.colliderect(target.rect):
                target.health -= 10
            self.attack_cooldown = 20 # Wait before next punch

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)
        # Draw attack visual
        if self.is_attacking:
            attack_visual = pygame.Rect(self.rect.centerx, self.rect.y, 60, 20)
            pygame.draw.rect(surface, (255, 255, 0), attack_visual)

# Create Fighters
player1 = Fighter(100, GROUND_Y - 100, BLUE)
player2 = Fighter(600, GROUND_Y - 100, RED)

# Main Game Loop
run = True
while run:
    clock.tick(FPS)
    screen.fill(WHITE)
    pygame.draw.line(screen, (0,0,0), (0, GROUND_Y), (SCREEN_WIDTH, GROUND_Y), 2)

    # Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_f: player1.attack(player2)
            if event.key == pygame.K_SPACE: player2.attack(player1)

    # Update Fighters
    player1.move(pygame.K_a, pygame.K_d)
    player2.move(pygame.K_LEFT, pygame.K_RIGHT)
    
    if player1.attack_cooldown > 0: player1.attack_cooldown -= 1
    if player2.attack_cooldown > 0: player2.attack_cooldown -= 1
    player1.is_attacking = player1.attack_cooldown > 15
    player2.is_attacking = player2.attack_cooldown > 15

    # Draw Everything
    player1.draw(screen)
    player2.draw(screen)
    
    # Simple Health Display
    pygame.display.set_caption(f"P1 Health: {player1.health} | P2 Health: {player2.health}")
    pygame.display.update()

pygame.quit()
