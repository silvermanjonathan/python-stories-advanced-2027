import math

import pygame

WIDTH, HEIGHT = 640, 400
SKY = (205, 228, 238)
GRASS = (124, 162, 98)
BARK = (92, 62, 40)
GREEN = (28, 88, 62)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

x = 320
y = 370
height = 0
wind = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    if height < 150:
        height = height + 0.5
    wind = wind + 0.05

    screen.fill(SKY)
    pygame.draw.rect(screen, GRASS, (0, 190, WIDTH, 210))
    s = height / 10
    lean = math.sin(wind) * s / 2
    pygame.draw.rect(screen, BARK, (x - s / 2, y - s * 2, s, s * 2))
    pygame.draw.polygon(screen, GREEN, [
        (x - s * 3, y - s), (x + lean, y - s * 7), (x + s * 3, y - s)])
    pygame.draw.polygon(screen, GREEN, [
        (x - s * 2, y - s * 5), (x + lean * 2, y - s * 10), (x + s * 2, y - s * 5)])
    pygame.display.flip()
    clock.tick(60)
