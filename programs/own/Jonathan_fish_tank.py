# Fish tank
# The idea: a diver says hello to the fish in a tank.
# There are many: fish. Each one has an x, a y, a size and a speed.
# There is one: a diver. The arrow keys move the diver.
# At the edge: a fish that leaves on the right comes back on the left.
# When they touch: 1 more hello, and the fish starts again on the left.
#
# Changes after testing
# 1. My partner held the left arrow key, and the diver left the window.
#    I made the diver stop at all four edges.

import random
import pygame

WIDTH = 800
HEIGHT = 600
BG = (20, 90, 140)
ORANGE = (255, 165, 0)
YELLOW = (255, 255, 0)
FISH_COUNT = 12


class Fish:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.size = random.randint(10, 25)
        self.speed = random.randint(1, 5)

    def step(self):
        self.x = self.x + self.speed
        if self.x > WIDTH:
            self.x = 0

    def draw(self):
        pygame.draw.circle(screen, ORANGE, (self.x, self.y), self.size)
        tail = self.x - 2 * self.size
        pygame.draw.polygon(screen, ORANGE, [(self.x, self.y), (tail, self.y - self.size), (tail, self.y + self.size)])


class Diver:
    def __init__(self):
        self.x = 400
        self.y = 300
        self.size = 25
        self.speed = 5

    def step(self, keys):
        if keys[pygame.K_LEFT]:
            self.x = self.x - self.speed
        if keys[pygame.K_RIGHT]:
            self.x = self.x + self.speed
        if keys[pygame.K_UP]:
            self.y = self.y - self.speed
        if keys[pygame.K_DOWN]:
            self.y = self.y + self.speed
        if self.x < 0:
            self.x = 0
        if self.x > WIDTH:
            self.x = WIDTH
        if self.y < 0:
            self.y = 0
        if self.y > HEIGHT:
            self.y = HEIGHT

    def touches(self, fish):
        gap = ((self.x - fish.x) ** 2 + (self.y - fish.y) ** 2) ** 0.5
        return gap < self.size + fish.size

    def draw(self):
        pygame.draw.circle(screen, YELLOW, (self.x, self.y), self.size)


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Fish tank")
clock = pygame.time.Clock()

school = []
for i in range(FISH_COUNT):
    school.append(Fish())

diver = Diver()
hellos = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    for fish in school:
        fish.step()

    diver.step(pygame.key.get_pressed())

    for fish in school:
        if diver.touches(fish):
            hellos = hellos + 1
            print(f"hellos: {hellos}")
            fish.x = -100

    screen.fill(BG)
    for fish in school:
        fish.draw()
    diver.draw()
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
