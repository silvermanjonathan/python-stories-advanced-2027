import pygame

WIDTH, HEIGHT = 640, 400
SKY = (196, 224, 240)
RED = (222, 82, 60)
WHITE = (255, 255, 255)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

player = pygame.Rect(100, 60, 40, 40)
vy = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x = player.x - 5
    if keys[pygame.K_RIGHT]:
        player.x = player.x + 5

    vy = vy + 1
    player.y = player.y + vy

    screen.fill(SKY)
    pygame.draw.rect(screen, RED, player)
    pygame.draw.circle(screen, WHITE, (player.x + 12, player.y + 14), 6)
    pygame.draw.circle(screen, WHITE, (player.x + 28, player.y + 14), 6)
    pygame.display.flip()
    clock.tick(60)
