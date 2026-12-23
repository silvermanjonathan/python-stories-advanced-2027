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
LOCKS = 2000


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


def random_code():
    code = ""
    for i in range(8):
        code = code + random.choice(DIGITS)
    return code


def birthday_code():
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    year = random.randint(2012, 2017)
    return f"{month:02}{day:02}{year}"


results = []
for i in range(LOCKS):
    results.append(count_tries(birthday_code()))
print(f"locks opened: {len(results)}")

counts = {}
for tries in results:
    counts[tries] = counts.get(tries, 0) + 1

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    screen.fill(BG)
    for tries in counts:
        tall = counts[tries] * 2
        pygame.draw.rect(screen, TEAL, (tries * WIDE, FLOOR - tall, WIDE - 1, tall))
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
