import pygame

# ---- main variables ----
WIDTH = 640
HEIGHT = 400
FPS = 60
SKY = (244, 240, 230)
BARK = (110, 74, 44)


def branches(x, y, spread, rise, depth):
    if depth > 0:
        pygame.draw.line(screen, BARK, (x, y), (x - spread, y - rise), 4)
        pygame.draw.line(screen, BARK, (x, y), (x + spread, y - rise), 4)
        branches(x - spread, y - rise, spread / 2, rise * 0.7, depth - 1)
        branches(x + spread, y - rise, spread / 2, rise * 0.7, depth - 1)


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

screen.fill(SKY)
pygame.draw.line(screen, BARK, (320, 390), (320, 300), 6)
branches(320, 300, 150, 90, 7)

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
