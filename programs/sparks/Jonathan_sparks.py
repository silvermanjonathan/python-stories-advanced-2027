import random
import pygame

# ---- main variables ----
WIDTH = 600
HEIGHT = 400
FPS = 60
GRAVITY = 0.15
BG = (244, 240, 230)
COLORS = [(190, 60, 40), (217, 120, 18), (14, 77, 82)]


class Spark:
    def __init__(self):
        self.x = 300
        self.y = 380
        self.dx = random.uniform(-2, 2)
        self.dy = random.uniform(-10, -7)
        self.color = random.choice(COLORS)

    def step(self):
        self.dy = self.dy + GRAVITY
        self.x = self.x + self.dx
        self.y = self.y + self.dy

    def draw(self):
        pygame.draw.circle(screen, self.color, (self.x, self.y), 5)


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

    sparks.append(Spark())
    if len(sparks) > 120:
        sparks.pop(0)

    for spark in sparks:
        spark.step()

    frame = frame + 1
    if frame % 300 == 0:
        print(f"frame {frame}: {len(sparks)} sparks")

    screen.fill(BG)
    for spark in sparks:
        spark.draw()
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
