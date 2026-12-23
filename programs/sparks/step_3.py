import random
import pygame

# ---- main variables ----
WIDTH = 600
HEIGHT = 400
FPS = 60
GRAVITY = 0.15
BG = (244, 240, 230)
COLORS = [(190, 60, 40), (217, 120, 18), (14, 77, 82)]

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

sparks = []
frame = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    sparks.append([300, 380, random.uniform(-2, 2), random.uniform(-10, -7), random.choice(COLORS)])
    if len(sparks) > 120:
        sparks.pop(0)

    for spark in sparks:
        spark[3] = spark[3] + GRAVITY
        spark[0] = spark[0] + spark[2]
        spark[1] = spark[1] + spark[3]

    frame = frame + 1
    if frame % 300 == 0:
        print(f"frame {frame}: {len(sparks)} sparks")

    screen.fill(BG)
    for spark in sparks:
        pygame.draw.circle(screen, spark[4], (spark[0], spark[1]), 5)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
