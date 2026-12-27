import random

import pygame

WIDTH, HEIGHT = 480, 480
BOARD = (22, 58, 96)
BLUE = (46, 116, 172)
GRAY = (178, 186, 192)
WHITE = (255, 255, 255)
RED = (222, 50, 44)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()


def peg(color, square, size):
    row, col = square
    pygame.draw.circle(screen, color, (65 + col * 50, 65 + row * 50), size)


sea = []
for row in range(8):
    for col in range(8):
        sea.append((row, col))

ship = [(0, 2), (0, 3), (0, 4), (0, 5)]
fired = []
hits = 0
targets = []

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    if hits == len(ship):
        row = random.randint(0, 7)
        col = random.randint(0, 4)
        ship = [(row, col), (row, col + 1), (row, col + 2), (row, col + 3)]
        fired = []
        targets = []
        hits = 0
    if hits < len(ship):
        shot = random.choice(sea)
        while shot in fired:
            shot = random.choice(sea)
        if targets:
            shot = targets.pop()
        fired.append(shot)
        if shot in ship:
            hits = hits + 1
            row, col = shot
            for near in [(row, col - 1), (row, col + 1), (row + 1, col), (row - 1, col)]:
                if near in sea and near not in fired:
                    targets.append(near)

    screen.fill(BOARD)
    for square in sea:
        peg(BLUE, square, 21)
    for square in ship:
        peg(GRAY, square, 21)
    for square in fired:
        if square in ship:
            peg(RED, square, 11)
        else:
            peg(WHITE, square, 11)
    pygame.display.flip()
    clock.tick(3)
