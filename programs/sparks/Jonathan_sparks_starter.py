# Fountain: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:34  Throw one dot up and pull it back down.
# STEP 1  1:01 to 2:37  Keep many sparks in five lists.
# STEP 2  3:30 to 3:40  Take the oldest spark out of four of the lists. Watch the colors.
# STEP 3  4:27 to 5:49  Keep everything about one spark in a small list of its own.
# STEP 4  6:42 to 7:37  Write a class, so every part of a spark has a name.

import random
import pygame

# ---- main variables ----
WIDTH = 600
HEIGHT = 400
FPS = 60
GRAVITY = 0.15
BG = (244, 240, 230)
# STEP 1: TAKE OUT this line.
RED = (190, 60, 40)
# STEP 1: PUT IN this line.
# COLORS = [(190, 60, 40), (217, 120, 18), (14, 77, 82)]


# STEP 4: PUT IN these 13 lines.
# ____ Spark:
#     def __init__(self):
#         ____.x = 300
#         self.y = 380
#         self.dx = random.uniform(-2, 2)
#         self.dy = random.uniform(-10, -7)
#         self.color = random.choice(COLORS)

#     def step(self):
#         self.dy = self.dy + ____
#         self.x = self.x + self.____
#         self.y = self.y + self.dy

#     def draw(self):
#         pygame.draw.circle(screen, self.color, (self.x, self.y), 5)


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# STEP 1: TAKE OUT these 4 lines.
x = 300
y = 380
dx = 1
dy = ____
# STEP 1: PUT IN these 5 lines.  STEP 3: TAKE OUT these 5 lines.
# xs = ____
# ys = []
# dxs = []
# dys = []
# colors = []
# STEP 3: PUT IN this line.
# sparks = ____
# STEP 1: PUT IN this line.
# frame = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # STEP 1: TAKE OUT these 5 lines.
    dy = dy + ____
    x = x + ____
    y = y + ____

    screen.fill(BG)
    pygame.draw.circle(screen, RED, (x, y), 5)
    # STEP 1: PUT IN these 5 lines.  STEP 3: TAKE OUT these 5 lines.
    # xs.____(300)
    # ys.append(380)
    # dxs.append(random.uniform(____, ____))
    # dys.append(random.uniform(-10, -7))
    # colors.append(random.____(COLORS))
    # STEP 2: PUT IN these 5 lines.  STEP 3: TAKE OUT these 5 lines.
    # if len(xs) > ____:
    #     xs.____(0)
    #     ys.pop(0)
    #     dxs.pop(0)
    #     dys.pop(0)

    # STEP 1: PUT IN these 5 lines.  STEP 3: TAKE OUT these 5 lines.
    # for i in range(len(____)):
    #     dys[i] = dys[i] + GRAVITY
    #     xs[i] = xs[i] + dxs[i]
    #     ys[i] = ys[i] + ____[i]

    # frame = frame + 1
    # STEP 1: PUT IN these 2 lines.  STEP 2: TAKE OUT these 2 lines.
    # if frame % 300 == 0:
    #     print(f"frame {frame}: {len(xs)} sparks in the lists")
    # STEP 2: PUT IN these 2 lines.  STEP 3: TAKE OUT these 2 lines.
    # if frame % 300 == 0:
    #     print(f"frame {frame}: {len(xs)} sparks, {len(colors)} colors")

    # STEP 1: PUT IN these 3 lines.  STEP 3: TAKE OUT these 3 lines.
    # screen.fill(BG)
    # for i in range(len(xs)):
    #     pygame.draw.circle(screen, colors[i], (xs[i], ys[i]), 5)
    # STEP 3: PUT IN this line.  STEP 4: TAKE OUT this line.
    # sparks.append([300, 380, random.uniform(-2, 2), random.uniform(-10, -7), random.choice(COLORS)])
    # STEP 4: PUT IN this line.
    # sparks.append(____())
    # STEP 3: PUT IN these 2 lines.
    # if len(sparks) > 120:
    #     sparks.____(0)

    # STEP 3: PUT IN these 4 lines.  STEP 4: TAKE OUT these 4 lines.
    # for spark in sparks:
    #     spark[3] = spark[____] + GRAVITY
    #     spark[0] = spark[0] + spark[____]
    #     spark[1] = spark[1] + spark[____]
    # STEP 4: PUT IN these 2 lines.
    # for spark in sparks:
    #     spark.____()

    # STEP 3: PUT IN these 4 lines.
    # frame = frame + 1
    # if frame % 300 == 0:
    #     print(f"frame {frame}: {len(sparks)} sparks")

    # screen.fill(BG)
    # STEP 3: PUT IN these 2 lines.  STEP 4: TAKE OUT these 2 lines.
    # for spark in sparks:
    #     pygame.draw.circle(screen, spark[4], (spark[0], spark[1]), 5)
    # STEP 4: PUT IN these 2 lines.
    # for spark in sparks:
    #     spark.____()
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
