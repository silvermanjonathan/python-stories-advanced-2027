import random

import pygame

WIDTH, HEIGHT = 640, 400
SKY = (196, 224, 240)
RED = (222, 82, 60)
GREEN = (52, 120, 88)
WHITE = (255, 255, 255)
GOLD = (240, 170, 0)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

player = pygame.Rect(100, 60, 40, 40)
vy = 0
standing = 0
platforms = [
    pygame.Rect(0, 360, 640, 40),
    pygame.Rect(60, 270, 150, 16),
    pygame.Rect(250, 180, 150, 16),
    pygame.Rect(440, 270, 150, 16),
    pygame.Rect(60, 90, 150, 16),
]
coin = pygame.Rect(320, 156, 24, 24)
score = 0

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
    if keys[pygame.K_UP] and standing:
        vy = -18

    standing = 0
    feet = player.bottom
    vy = vy + 1
    player.y = player.y + vy
    for p in platforms:
        if feet <= p.top and player.colliderect(p):
            player.bottom = p.top
            vy = 0
            standing = 1

    if player.colliderect(coin):
        score = score + 1
        p = random.choice(platforms)
        coin.midbottom = (random.randint(p.left + 20, p.right - 20), p.top)

    screen.fill(SKY)
    pygame.draw.circle(screen, GOLD, coin.center, 12)
    for p in platforms:
        pygame.draw.rect(screen, GREEN, p)
    pygame.draw.rect(screen, RED, player)
    pygame.draw.circle(screen, WHITE, (player.x + 12, player.y + 14), 6)
    pygame.draw.circle(screen, WHITE, (player.x + 28, player.y + 14), 6)
    pygame.display.flip()
    clock.tick(60)
