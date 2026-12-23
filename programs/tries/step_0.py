import random
import pygame

# ---- main variables ----
WIDTH = 720
HEIGHT = 400
FPS = 60
BG = (244, 240, 230)
TEAL = (14, 77, 82)
FLOOR = 380
WIDE = 8
DIGITS = "0123456789"


def score(guess, secret):
    hits = 0
    for i in range(len(secret)):
        if guess[i] == secret[i]:
            hits = hits + 1
    return hits


def count_tries(secret):
    guess = "0" * len(secret)
    tries = 1
    for spot in range(len(secret)):
        best = guess
        digit = 1
        while digit < 10 and score(best, secret) == score(guess, secret):
            best = guess[:spot] + DIGITS[digit] + guess[spot + 1:]
            digit = digit + 1
            tries = tries + 1
        if score(best, secret) > score(guess, secret):
            guess = best
    return tries


tries = count_tries("47039162")
print(f"tries: {tries}")

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    screen.fill(BG)
    pygame.draw.rect(screen, TEAL, (0, FLOOR - tries * 4, WIDE - 1, tries * 4))
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
