import random
import pygame

# ---- main variables ----
WIDTH = 600
HEIGHT = 400
FPS = 60
GRAVITY = 0.15
BG = (244, 240, 230)
RED = (190, 60, 40)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

x = 300
y = 380
dx = 1
dy = -9

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    dy = dy + GRAVITY
    x = x + dx
    y = y + dy

    screen.fill(BG)
    pygame.draw.circle(screen, RED, (x, y), 5)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
