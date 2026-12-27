# Lock survey: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:33  Open one lock, and draw the number of tries as a bar.
# STEP 1  0:55 to 2:06  Open 90 locks, and draw a bar for each one.
# STEP 2  2:37 to 3:34  Count how many locks took each number of tries, and draw the counts.
# STEP 3  3:57 to 4:00  Open 2,000 locks, and make the bars shorter.
# STEP 4  5:10 to 5:34  Make the codes out of birthdays.
# STEP 5  6:03 to 7:32  Write two functions, and draw both hills in one window. The orange hill will cover a part of the other one.
# STEP 6  7:53 to 7:54  Put the first hill higher up in the window, so you can see both.

import random
import pygame

# ---- main variables ----
WIDTH = 720
HEIGHT = 400
FPS = 60
BG = (244, 240, 230)
TEAL = (14, 77, 82)
# STEP 5: PUT IN this line.
# ORANGE = (217, 120, 18)
FLOOR = 380
WIDE = 8
DIGITS = "0123456789"
# STEP 1: PUT IN this line.  STEP 3: TAKE OUT this line.
# LOCKS = ____
# STEP 3: PUT IN this line.
# LOCKS = ____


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


# STEP 1: TAKE OUT these 2 lines.
tries = ____("47039162")
print(f"tries: {tries}")
# STEP 1: PUT IN these 5 lines.
# def random_code():
#     code = ""
#     for i in range(8):
#         code = code + random.____(DIGITS)
#     return code


# STEP 4: PUT IN these 5 lines.
# def birthday_code():
#     month = random.randint(1, ____)
#     day = random.randint(1, ____)
#     year = random.randint(2012, 2017)
#     return f"{month:02}{day:02}{____}"


# STEP 1: PUT IN this line.  STEP 5: TAKE OUT this line.
# results = ____
# STEP 1: PUT IN these 2 lines.  STEP 4: TAKE OUT these 2 lines.
# for i in range(____):
#     results.append(count_tries(random_code()))
# STEP 4: PUT IN these 2 lines.  STEP 5: TAKE OUT these 2 lines.
# for i in range(LOCKS):
#     results.append(count_tries(____()))
# STEP 1: PUT IN this line.  STEP 5: TAKE OUT this line.
# print(f"locks opened: {len(results)}")

# STEP 2: PUT IN these 3 lines.  STEP 5: TAKE OUT these 3 lines.
# counts = ____
# for tries in results:
#     counts[tries] = counts.get(tries, ____) + 1
# STEP 5: PUT IN these 15 lines.
# def survey(name, ____):
#     results = []
#     for i in range(LOCKS):
#         results.append(count_tries(____()))
#     print(f"{name}: {sum(results) / ____} tries on average")

#     counts = {}
#     for tries in results:
#         counts[tries] = counts.get(tries, 0) + 1
#     ____ counts


# def draw_hill(counts, ____, ____):
#     for tries in counts:
#         tall = counts[tries]
#         pygame.draw.rect(screen, color, (tries * WIDE, floor - tall, WIDE - 1, tall))


# random_counts = survey("random codes", random_code)
# birthday_counts = survey("birthday codes", ____)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    screen.fill(BG)
    # STEP 1: TAKE OUT this line.
    pygame.draw.rect(screen, TEAL, (0, FLOOR - ____, WIDE - 1, ____))
    # STEP 1: PUT IN these 4 lines.  STEP 2: TAKE OUT these 4 lines.
    # x = 0
    # for tries in ____:
    #     pygame.draw.rect(screen, TEAL, (x, FLOOR - tries * 4, WIDE - 1, tries * 4))
    #     x = x + ____
    # STEP 2: PUT IN these 3 lines.  STEP 3: TAKE OUT these 3 lines.
    # for tries in ____:
    #     tall = counts[____] * 20
    #     pygame.draw.rect(screen, TEAL, (____ * WIDE, FLOOR - tall, WIDE - 1, tall))
    # STEP 3: PUT IN these 3 lines.  STEP 5: TAKE OUT these 3 lines.
    # for tries in counts:
    #     tall = counts[tries] * ____
    #     pygame.draw.rect(screen, TEAL, (tries * WIDE, FLOOR - tall, WIDE - 1, tall))
    # STEP 5: PUT IN this line.  STEP 6: TAKE OUT this line.
    # draw_hill(random_counts, TEAL, FLOOR)
    # STEP 6: PUT IN this line.
    # draw_hill(random_counts, TEAL, ____)
    # STEP 5: PUT IN this line.
    # draw_hill(birthday_counts, ____, FLOOR)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
