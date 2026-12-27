import pygame

WIDTH, HEIGHT = 640, 400
WALL = (52, 84, 112)
FLOOR = (206, 150, 92)
ORANGE = (240, 122, 40)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

x, y = 100, 300
vx = 8
vy = -14

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    vy = vy + 0.5
    x = x + vx
    y = y + vy
    if y > HEIGHT + 100:
        x, y = 100, 300
        vy = -14

    screen.fill(WALL)
    pygame.draw.rect(screen, FLOOR, (0, 360, WIDTH, 40))
    pygame.draw.circle(screen, ORANGE, (x, y), 16)
    pygame.display.flip()
    clock.tick(60)
