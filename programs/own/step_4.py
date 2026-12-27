# My program
# The idea:
# There are many:
# There is one:
# At the edge:
# When they touch:

import random
import pygame

WIDTH = 800
HEIGHT = 600
BG = (47, 79, 79)
ORANGE = (255, 165, 0)
WHITE = (255, 255, 255)
THING_COUNT = 20


class Thing:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.size = random.randint(10, 30)
        self.speed = random.randint(1, 5)

    def step(self):
        self.x = self.x + self.speed
        if self.x > WIDTH:
            self.x = 0

    def draw(self):
        pygame.draw.circle(screen, ORANGE, (self.x, self.y), self.size)


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My program")
clock = pygame.time.Clock()

things = []
for i in range(THING_COUNT):
    things.append(Thing())


running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    for thing in things:
        thing.step()

    screen.fill(BG)
    for thing in things:
        thing.draw()
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
