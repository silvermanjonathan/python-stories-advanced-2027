import math
import random

import pygame

WIDTH, HEIGHT = 640, 400
SKY = (205, 228, 238)
GRASS = (124, 162, 98)
BARK = (92, 62, 40)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()


class Tree:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.height = 0
        self.tallest = random.randint(40, 90) + (y - 200) / 2
        fade = (400 - y) // 3
        self.color = (20 + fade, 80 + fade, 60 + fade)

    def grow(self):
        if self.height < self.tallest:
            self.height = self.height + 0.5

    def draw(self):
        x, y, s = self.x, self.y, self.height / 10
        lean = math.sin(wind + x / 80) * s / 2
        pygame.draw.rect(screen, BARK, (x - s / 2, y - s * 2, s, s * 2))
        pygame.draw.polygon(screen, self.color, [
            (x - s * 3, y - s), (x + lean, y - s * 7), (x + s * 3, y - s)])
        pygame.draw.polygon(screen, self.color, [
            (x - s * 2, y - s * 5), (x + lean * 2, y - s * 10), (x + s * 2, y - s * 5)])


trees = []
for y in range(200, 396, 5):
    trees.append(Tree(random.randint(0, WIDTH), y))

wind = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    wind = wind + 0.05
    if random.randint(1, 40) == 1:
        old = random.choice(trees)
        old.x = random.randint(0, WIDTH)
        old.height = 0

    screen.fill(SKY)
    pygame.draw.rect(screen, GRASS, (0, 190, WIDTH, 210))
    for tree in trees:
        tree.grow()
        tree.draw()
    pygame.display.flip()
    clock.tick(60)
