# Tree: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:27  Draw a trunk and two branches.
# STEP 1  1:16 to 1:41  Put the two lines in a function, and call it three times.
# STEP 2  2:31 to 2:38  Let the function call itself. The program will stop with an error.
# STEP 3  3:36 to 4:06  Count down, so the function knows when to stop.
# STEP 4  4:32 to 5:31  Make every row of branches shorter than the last one.

import pygame

# ---- main variables ----
WIDTH = 640
HEIGHT = 400
FPS = 60
SKY = (244, 240, 230)
BARK = (110, 74, 44)


# STEP 1: PUT IN these 3 lines.  STEP 3: TAKE OUT these 3 lines.
# ____ branches(x, y):
#     pygame.draw.line(screen, BARK, (x, y), (x ____, y ____), 4)
#     pygame.draw.line(screen, BARK, (x, y), (x ____, y ____), 4)
    # STEP 2: PUT IN these 2 lines.  STEP 3: TAKE OUT these 2 lines.
    # ____(x - 100, y - 70)
    # branches(____, ____)
# STEP 3: PUT IN these 6 lines.  STEP 4: TAKE OUT these 6 lines.
# def branches(x, y, depth):
#     if depth > ____:
#         pygame.draw.line(screen, BARK, (x, y), (x - 100, y - 70), 4)
#         pygame.draw.line(screen, BARK, (x, y), (x + 100, y - 70), 4)
#         branches(x - 100, y - 70, ____)
#         branches(x + 100, y - 70, ____)
# STEP 4: PUT IN these 6 lines.
# def branches(x, y, spread, rise, depth):
#     if depth > 0:
#         pygame.draw.line(screen, BARK, (x, y), (x - ____, y - ____), 4)
#         pygame.draw.line(screen, BARK, (x, y), (x + spread, y - rise), 4)
#         branches(x - spread, y - rise, spread / ____, rise * ____, depth - 1)
#         branches(x + spread, y - rise, spread / 2, rise * 0.7, depth - 1)


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

screen.fill(SKY)
pygame.draw.line(screen, BARK, (320, 390), (320, ____), 6)
# STEP 1: TAKE OUT these 2 lines.
pygame.draw.line(screen, BARK, (320, 300), (____, ____), 4)
pygame.draw.line(screen, BARK, (320, 300), (____, ____), 4)
# STEP 1: PUT IN this line.  STEP 3: TAKE OUT this line.
# branches(____, ____)
# STEP 3: PUT IN this line.  STEP 4: TAKE OUT this line.
# branches(320, 300, ____)
# STEP 4: PUT IN this line.
# branches(320, 300, ____, ____, ____)
# STEP 1: PUT IN these 2 lines.  STEP 2: TAKE OUT these 2 lines.
# branches(220, 230)
# branches(420, 230)

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
