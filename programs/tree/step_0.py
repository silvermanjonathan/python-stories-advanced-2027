import pygame

# ---- main variables ----
WIDTH = 640
HEIGHT = 400
FPS = 60
SKY = (244, 240, 230)
BARK = (110, 74, 44)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

screen.fill(SKY)
pygame.draw.line(screen, BARK, (320, 390), (320, 300), 6)
pygame.draw.line(screen, BARK, (320, 300), (220, 230), 4)
pygame.draw.line(screen, BARK, (320, 300), (420, 230), 4)

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
