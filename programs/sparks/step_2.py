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

xs = []
ys = []
dxs = []
dys = []
colors = []
frame = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    xs.append(300)
    ys.append(380)
    dxs.append(random.uniform(-2, 2))
    dys.append(random.uniform(-10, -7))
    colors.append(random.choice(COLORS))
    if len(xs) > 120:
        xs.pop(0)
        ys.pop(0)
        dxs.pop(0)
        dys.pop(0)

    for i in range(len(xs)):
        dys[i] = dys[i] + GRAVITY
        xs[i] = xs[i] + dxs[i]
        ys[i] = ys[i] + dys[i]

    frame = frame + 1
    if frame % 300 == 0:
        print(f"frame {frame}: {len(xs)} sparks, {len(colors)} colors")

    screen.fill(BG)
    for i in range(len(xs)):
        pygame.draw.circle(screen, colors[i], (xs[i], ys[i]), 5)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
