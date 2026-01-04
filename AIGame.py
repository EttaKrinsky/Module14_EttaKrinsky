import pygame
import random

# Initialize pygame
pygame.init()

# Set up the game window
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Catcher")

# Define colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Define fonts
font = pygame.font.SysFont('Arial', 24)

# Player Class
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.center = (WIDTH // 2, HEIGHT - 30)
        self.speed = 5

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += self.speed

# Falling Objects (Coins and Bombs)
class FallingObject(pygame.sprite.Sprite):
    def __init__(self, type):
        super().__init__()
        self.type = type
        self.image = pygame.Surface((30, 30))
        if self.type == "coin":
            self.image.fill(GREEN)
        elif self.type == "bomb":
            self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - 30)
        self.rect.y = random.randint(-150, -30)
        self.speed = random.randint(3, 5)

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > HEIGHT:
            self.rect.y = random.randint(-150, -30)
            self.rect.x = random.randint(0, WIDTH - 30)

# Game setup
player = Player()
player_group = pygame.sprite.Group()
player_group.add(player)

falling_objects = pygame.sprite.Group()

for _ in range(5):  # Create 5 falling objects (coins and bombs)
    obj_type = random.choice(["coin", "bomb"])
    obj = FallingObject(obj_type)
    falling_objects.add(obj)

score = 0
lives = 3
clock = pygame.time.Clock()

# Game Loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update game logic
    player_group.update()
    falling_objects.update()

    # Check for collisions with coins or bombs
    for obj in falling_objects:
        if obj.type == "coin" and obj.rect.colliderect(player.rect):
            score += 10
            obj.rect.y = random.randint(-150, -30)
            obj.rect.x = random.randint(0, WIDTH - 30)

        elif obj.type == "bomb" and obj.rect.colliderect(player.rect):
            lives -= 1
            obj.rect.y = random.randint(-150, -30)
            obj.rect.x = random.randint(0, WIDTH - 30)

    # Game over condition
    if lives <= 0:
        running = False

    # Fill the screen with white color
    screen.fill(WHITE)

    # Draw the sprites
    player_group.draw(screen)
    falling_objects.draw(screen)

    # Display score and lives
    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    lives_text = font.render(f"Lives: {lives}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))
    screen.blit(lives_text, (WIDTH - lives_text.get_width() - 10, 10))

    # Update the display
    pygame.display.flip()

    # Set the frame rate
    clock.tick(60)

# Game over message
screen.fill(WHITE)
game_over_text = font.render("GAME OVER!", True, (0, 0, 0))
final_score_text = font.render(f"Final Score: {score}", True, (0, 0, 0))
screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 30))
screen.blit(final_score_text, (WIDTH // 2 - final_score_text.get_width() // 2, HEIGHT // 2))
pygame.display.flip()

# Wait for a while before quitting
pygame.time.wait(2000)

# Quit pygame
pygame.quit()