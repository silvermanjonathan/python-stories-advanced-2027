# Battleship hunter: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:59  Draw the sea and a ship, and fire at random squares.
# STEP 1  1:20 to 2:10  Keep every shot in a list. Red is a hit and white is a miss.
# STEP 2  3:02 to 3:07  If the square has been fired at before, pick another one. Close the window within 20 seconds, because the program freezes when no squares are left.
# STEP 3  3:31 to 3:52  Count the hits, and stop when the whole ship is hit.
# STEP 4  4:21 to 5:12  After a hit, try the four squares around it.
# STEP 5  5:59 to 6:06  Keep only the squares that are worth a shot.
# STEP 6  6:27 to 6:47  When the ship is sunk, put a new one in a random place.

import random

import pygame

WIDTH, HEIGHT = 480, 480
BOARD = (22, 58, 96)
BLUE = (46, 116, 172)
GRAY = (178, 186, 192)
WHITE = (255, 255, 255)
# STEP 1: PUT IN this line.
# RED = (222, 50, 44)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()


def peg(color, square, size):
    row, col = square
    pygame.draw.circle(screen, color, (65 + col * 50, 65 + row * 50), size)


sea = []
for row in range(____):
    for col in range(8):
        sea.____((row, col))

ship = [(0, 2), (0, 3), (0, 4), (0, 5)]
# STEP 1: PUT IN this line.
# fired = ____
# STEP 3: PUT IN this line.
# hits = ____
# STEP 4: PUT IN this line.
# targets = ____

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # STEP 6: PUT IN these 7 lines.
    # if hits ____ len(ship):
    #     row = random.randint(____, ____)
    #     col = random.randint(0, 4)
    #     ship = [(row, col), (row, col + 1), (row, col + 2), (row, col + 3)]
    #     fired = []
    #     targets = []
    #     hits = ____
    # STEP 3: TAKE OUT this line.
    shot = random.____(sea)
    # STEP 2: PUT IN these 2 lines.  STEP 3: TAKE OUT these 2 lines.
    # ____ shot in fired:
    #     shot = random.choice(sea)
    # STEP 1: PUT IN this line.  STEP 3: TAKE OUT this line.
    # fired.append(____)
    # STEP 3: PUT IN these 4 lines.
    # if hits < ____(ship):
    #     shot = random.choice(sea)
    #     while shot in fired:
    #         shot = random.choice(sea)
        # STEP 4: PUT IN these 2 lines.
        # if targets:
        #     shot = targets.____()
        # STEP 3: PUT IN this line.
        # fired.append(shot)
        # STEP 3: PUT IN these 2 lines.  STEP 5: TAKE OUT these 2 lines.
        # if shot in ship:
        #     hits = hits ____
            # STEP 4: PUT IN these 3 lines.  STEP 5: TAKE OUT these 3 lines.
            # row, col = shot
            # for near in [(row, col ____), (row, col ____), (row + 1, col), (row - 1, col)]:
            #     targets.append(____)
        # STEP 5: PUT IN these 6 lines.
        # if shot in ship:
        #     hits = hits + 1
        #     row, col = shot
        #     for near in [(row, col - 1), (row, col + 1), (row + 1, col), (row - 1, col)]:
        #         if near ____ sea and near ____ fired:
        #             targets.append(near)

    screen.fill(BOARD)
    for square in sea:
        peg(BLUE, square, 21)
    for square in ship:
        peg(GRAY, square, 21)
    # STEP 1: TAKE OUT this line.
    peg(WHITE, shot, 11)
    # STEP 1: PUT IN these 5 lines.
    # for square in fired:
    #     if square ____ ship:
    #         peg(RED, square, 11)
    #     else:
    #         peg(WHITE, square, 11)
    pygame.display.flip()
    clock.tick(3)
