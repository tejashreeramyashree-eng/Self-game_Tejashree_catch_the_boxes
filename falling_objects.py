import pygame, random

pygame.init()
WIDTH, HEIGHT = 500, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Falling Objects")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

player_width = 80
player_height = 20
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - 40
player_speed = 7

obj_width = 30
obj_height = 30
obj_x = random.randint(0, WIDTH - obj_width)
obj_y = -obj_height
obj_speed = 5

score = 0
font = pygame.font.Font(None, 36)

running = True
clock = pygame.time.Clock()

while running:
    clock.tick(60)
    screen.fill(WHITE)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_width:
        player_x += player_speed

    obj_y += obj_speed
    if obj_y > HEIGHT:
        obj_y = -obj_height
        obj_x = random.randint(0, WIDTH - obj_width)

    if (player_x < obj_x + obj_width and player_x + player_width > obj_x and
        player_y < obj_y + obj_height and player_y + player_height > obj_y):
        score += 1
        obj_y = -obj_height
        obj_x = random.randint(0, WIDTH - obj_width)

    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_width, player_height))
    pygame.draw.rect(screen, RED, (obj_x, obj_y, obj_width, obj_height))

    score_text = font.render(f"Score: {score}", True, (0,0,0))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

pygame.quit()
