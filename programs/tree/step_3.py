import pygame

# ---- main variables ----
WIDTH = 640
HEIGHT = 400
FPS = 60
SKY = (244, 240, 230)
BARK = (110, 74, 44)


def branches(x, y, depth):
    if depth > 0:
        pygame.draw.line(screen, BARK, (x, y), (x - 100, y - 70), 4)
        pygame.draw.line(screen, BARK, (x, y), (x + 100, y - 70), 4)
        branches(x - 100, y - 70, depth - 1)
        branches(x + 100, y - 70, depth - 1)


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

screen.fill(SKY)
pygame.draw.line(screen, BARK, (320, 390), (320, 300), 6)
branches(320, 300, 4)

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
