# Platform jump: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:48  Move a player with the arrow keys.
# STEP 1  1:00 to 1:39  Pull the player down with gravity.
# STEP 2  1:56 to 2:43  Put down some ground and stop the player on it.
# STEP 3  3:00 to 3:04  Jump with the up arrow key.
# STEP 4  3:30 to 4:13  Jump only when the player is standing on something.
# STEP 5  4:32 to 5:08  Use a list of platforms. The ground is the first one.
# STEP 6  5:31 to 6:10  Land only when the player comes from above.
# STEP 7  6:33 to 7:10  Add a gold coin that moves each time you get it.

# STEP 7: PUT IN this line.
# import random

import pygame

WIDTH, HEIGHT = 640, 400
SKY = (196, 224, 240)
RED = (222, 82, 60)
# STEP 2: PUT IN this line.
# GREEN = (52, 120, 88)
WHITE = (255, 255, 255)
# STEP 7: PUT IN this line.
# GOLD = (240, 170, 0)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

player = pygame.Rect(100, 60, 40, 40)
# STEP 1: PUT IN this line.
# vy = 0
# STEP 4: PUT IN this line.
# standing = 0
# STEP 2: PUT IN this line.  STEP 5: TAKE OUT this line.
# ground = pygame.Rect(0, 360, 640, 40)
# STEP 5: PUT IN these 7 lines.
# platforms = [
#     pygame.Rect(0, 360, 640, 40),
#     pygame.Rect(60, ____, 150, 16),
#     pygame.Rect(250, 180, 150, 16),
#     pygame.Rect(440, 270, 150, 16),
#     pygame.Rect(60, 90, 150, 16),
# ]
# STEP 7: PUT IN these 2 lines.
# coin = pygame.Rect(320, 156, 24, 24)
# score = ____

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    keys = pygame.key.get_pressed()
    if keys[pygame.____]:
        player.x = player.x ____
    if keys[pygame.K_RIGHT]:
        player.x = player.x ____
    # STEP 3: PUT IN these 2 lines.  STEP 4: TAKE OUT these 2 lines.
    # if keys[pygame.____]:
    #     vy = ____
    # STEP 4: PUT IN these 3 lines.
    # if keys[pygame.K_UP] ____ standing:
    #     vy = -18

    # standing = 0
    # STEP 6: PUT IN this line.
    # feet = player.____
    # STEP 1: PUT IN these 2 lines.
    # vy = vy ____
    # player.y = player.y + ____
    # STEP 2: PUT IN these 3 lines.  STEP 5: TAKE OUT these 3 lines.
    # if player.____(ground):
    #     player.bottom = ground.____
    #     vy = ____
        # STEP 4: PUT IN this line.  STEP 5: TAKE OUT this line.
        # standing = ____

    # STEP 5: TAKE OUT this line.
    screen.fill(SKY)
    # STEP 2: PUT IN this line.  STEP 5: TAKE OUT this line.
    # pygame.draw.rect(screen, GREEN, ground)
    # STEP 5: PUT IN these 5 lines.  STEP 6: TAKE OUT these 5 lines.
    # for p in ____:
    #     if player.colliderect(p):
    #         player.bottom = p.____
    #         vy = 0
    #         standing = 1
    # STEP 6: PUT IN these 5 lines.
    # for p in platforms:
    #     if feet ____ p.top and player.colliderect(p):
    #         player.bottom = p.top
    #         vy = 0
    #         standing = 1

    # STEP 7: PUT IN these 4 lines.
    # if player.colliderect(____):
    #     score = score ____
    #     p = random.____(platforms)
    #     coin.midbottom = (random.randint(p.left + 20, p.right - 20), p.top)

    # STEP 5: PUT IN this line.
    # screen.fill(SKY)
    # STEP 7: PUT IN this line.
    # pygame.draw.circle(screen, GOLD, coin.center, 12)
    # STEP 5: PUT IN these 2 lines.
    # for p in platforms:
    #     pygame.draw.rect(screen, GREEN, p)
    pygame.draw.rect(screen, RED, player)
    pygame.draw.circle(screen, WHITE, (player.x + 12, player.y + 14), 6)
    pygame.draw.circle(screen, WHITE, (player.x + 28, player.y + 14), 6)
    pygame.display.flip()
    clock.tick(60)
