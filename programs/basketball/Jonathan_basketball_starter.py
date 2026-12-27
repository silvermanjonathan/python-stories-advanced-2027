# Basketball: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:30  Give the ball two speeds and let it fly.
# STEP 1  0:43 to 0:45  Pull the ball down with gravity.
# STEP 2  1:35 to 1:41  Bring the ball back when it is gone.
# STEP 3  1:59 to 3:19  Aim with the mouse and throw with a click.
# STEP 4  3:37 to 4:11  Add a hoop and count the baskets.
# STEP 5  4:32 to 5:12  Count each basket only one time.
# STEP 6  6:00 to 6:02  Count a basket only when the ball is on its way down.
# STEP 7  6:21 to 6:35  Move the hoop after every basket.

# STEP 7: PUT IN this line.
# import random

import pygame

WIDTH, HEIGHT = 640, 400
WALL = (52, 84, 112)
FLOOR = (206, 150, 92)
ORANGE = (240, 122, 40)
# STEP 3: PUT IN this line.
# WHITE = (255, 255, 255)
# STEP 4: PUT IN this line.
# RED = (226, 62, 52)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

x, y = 100, 300
# STEP 3: TAKE OUT these 2 lines.
vx = ____
vy = ____
# STEP 3: PUT IN these 2 lines.
# vx, vy = 0, 0
# flying = 0
# STEP 4: PUT IN these 2 lines.
# hoop = pygame.Rect(470, 160, 76, 50)
# score = ____
# STEP 5: PUT IN this line.
# scored = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0
        # STEP 3: PUT IN these 5 lines.
        # if event.type == pygame.MOUSEBUTTONDOWN and not flying:
        #     mx, my = event.____
        #     vx = (____) / 12
        #     vy = (____) / 12
        #     flying = ____
            # STEP 5: PUT IN this line.
            # scored = 0

    # STEP 1: PUT IN this line.  STEP 3: TAKE OUT this line.
    # vy = vy ____
    # STEP 3: TAKE OUT these 2 lines.
    x = x + ____
    y = y + ____
    # STEP 2: PUT IN these 3 lines.  STEP 3: TAKE OUT these 3 lines.
    # if y > ____ + 100:
    #     x, y = ____, ____
    #     vy = -14
    # STEP 3: PUT IN these 7 lines.
    # if flying:
    #     vy = vy + 0.5
    #     x = x + vx
    #     y = y + vy
    # if y > HEIGHT + 100:
    #     x, y = 100, 300
    #     flying = 0
        # STEP 7: PUT IN these 3 lines.
        # if ____:
        #     hoop.x = random.____(260, 540)
        #     hoop.y = random.randint(80, 240)
    # STEP 4: PUT IN these 2 lines.  STEP 5: TAKE OUT these 2 lines.
    # if hoop.____(x, y):
    #     score = score ____
    # STEP 5: PUT IN these 3 lines.  STEP 6: TAKE OUT these 3 lines.
    # if hoop.collidepoint(x, y) and ____ scored:
    #     score = score + 1
    #     scored = ____
    # STEP 6: PUT IN these 3 lines.
    # if hoop.collidepoint(x, y) and not scored and vy ____:
    #     score = score + 1
    #     scored = 1

    screen.fill(WALL)
    pygame.draw.rect(screen, FLOOR, (0, 360, WIDTH, 40))
    # STEP 3: PUT IN these 2 lines.
    # if not flying:
    #     pygame.draw.line(screen, WHITE, (x, y), pygame.mouse.get_pos(), 3)
    pygame.draw.circle(screen, ORANGE, (x, y), 16)
    # STEP 4: PUT IN these 5 lines.
    # pygame.draw.rect(screen, WHITE, (hoop.right, hoop.y - 60, 10, 90))
    # pygame.draw.rect(screen, RED, (hoop.x, hoop.y, 76, 8))
    # for i in range(5):
    #     pygame.draw.line(screen, WHITE,
    #         (hoop.x + i * 19, hoop.y + 8), (hoop.x + 14 + i * 12, hoop.bottom), 2)
    pygame.display.flip()
    clock.tick(60)
