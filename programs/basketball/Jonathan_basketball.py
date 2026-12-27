import random

import pygame

WIDTH, HEIGHT = 640, 400
WALL = (52, 84, 112)
FLOOR = (206, 150, 92)
ORANGE = (240, 122, 40)
WHITE = (255, 255, 255)
RED = (226, 62, 52)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

x, y = 100, 300
vx, vy = 0, 0
flying = 0
hoop = pygame.Rect(470, 160, 76, 50)
score = 0
scored = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0
        if event.type == pygame.MOUSEBUTTONDOWN and not flying:
            mx, my = event.pos
            vx = (mx - x) / 12
            vy = (my - y) / 12
            flying = 1
            scored = 0

    if flying:
        vy = vy + 0.5
        x = x + vx
        y = y + vy
    if y > HEIGHT + 100:
        x, y = 100, 300
        flying = 0
        if scored:
            hoop.x = random.randint(260, 540)
            hoop.y = random.randint(80, 240)
    if hoop.collidepoint(x, y) and not scored and vy > 0:
        score = score + 1
        scored = 1

    screen.fill(WALL)
    pygame.draw.rect(screen, FLOOR, (0, 360, WIDTH, 40))
    if not flying:
        pygame.draw.line(screen, WHITE, (x, y), pygame.mouse.get_pos(), 3)
    pygame.draw.circle(screen, ORANGE, (x, y), 16)
    pygame.draw.rect(screen, WHITE, (hoop.right, hoop.y - 60, 10, 90))
    pygame.draw.rect(screen, RED, (hoop.x, hoop.y, 76, 8))
    for i in range(5):
        pygame.draw.line(screen, WHITE,
            (hoop.x + i * 19, hoop.y + 8), (hoop.x + 14 + i * 12, hoop.bottom), 2)
    pygame.display.flip()
    clock.tick(60)
