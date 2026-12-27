# Forest: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:55  Draw a tree that grows on every frame.
# STEP 1  1:42 to 1:47  Stop the tree at one height.
# STEP 2  2:05 to 2:38  Make some wind.
# STEP 3  3:01 to 4:32  Write one plan for a tree, and build 40 trees from it.
# STEP 4  4:56 to 5:03  Give each tree its own height, and let the wind get to it at its own time.
# STEP 5  5:29 to 5:58  Make the trees far away shorter and paler.
# STEP 6  6:54 to 6:59  Build the trees in order, from the back to the front.
# STEP 7  7:22 to 8:14  Let an old tree disappear and a new one grow in another place.

# STEP 2: PUT IN this line.
# import ____
# STEP 3: PUT IN this line.
# import random

import pygame

WIDTH, HEIGHT = 640, 400
SKY = (205, 228, 238)
GRASS = (124, 162, 98)
BARK = (92, 62, 40)
# STEP 5: TAKE OUT this line.
GREEN = (28, 88, 62)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

# STEP 3: TAKE OUT these 3 lines.
x = 320
y = 370
height = 0

# STEP 3: PUT IN these 5 lines.
# class ____:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#         self.height = ____
        # STEP 3: PUT IN this line.  STEP 4: TAKE OUT this line.
        # self.tallest = 150
        # STEP 4: PUT IN this line.  STEP 5: TAKE OUT this line.
        # self.tallest = random.____(60, 180)
        # STEP 5: PUT IN these 3 lines.
        # self.tallest = random.randint(40, 90) + (y - 200) / 2
        # fade = (400 - ____) // 3
        # self.color = (20 + ____, 80 + ____, 60 + ____)

    # STEP 3: PUT IN these 5 lines.
    # def grow(self):
    #     if self.height < self.____:
    #         self.height = self.height + 0.5

    # def draw(self):
    #     x, y, s = self.x, self.y, self.height / 10
        # STEP 3: PUT IN this line.  STEP 4: TAKE OUT this line.
        # lean = math.sin(wind) * s / 2
        # STEP 4: PUT IN this line.
        # lean = math.sin(wind + ____ / 80) * s / 2
        # STEP 3: PUT IN this line.
        # pygame.draw.rect(screen, BARK, (x - s / 2, y - s * 2, s, s * 2))
        # STEP 3: PUT IN these 4 lines.  STEP 5: TAKE OUT these 4 lines.
        # pygame.draw.polygon(screen, GREEN, [
        #     (x - s * 3, y - s), (x + lean, y - s * 7), (x + s * 3, y - s)])
        # pygame.draw.polygon(screen, GREEN, [
        #     (x - s * 2, y - s * 5), (x + lean * 2, y - s * 10), (x + s * 2, y - s * 5)])
        # STEP 5: PUT IN these 4 lines.
        # pygame.draw.polygon(screen, self.____, [
        #     (x - s * 3, y - s), (x + lean, y - s * 7), (x + s * 3, y - s)])
        # pygame.draw.polygon(screen, self.color, [
        #     (x - s * 2, y - s * 5), (x + lean * 2, y - s * 10), (x + s * 2, y - s * 5)])


# STEP 3: PUT IN this line.
# trees = []
# STEP 3: PUT IN these 3 lines.  STEP 6: TAKE OUT these 3 lines.
# for i in range(____):
#     y = random.randint(200, 395)
#     trees.____(Tree(random.randint(0, WIDTH), y))
# STEP 6: PUT IN these 2 lines.
# for y in range(____, ____, 5):
#     trees.append(Tree(random.randint(0, WIDTH), y))

# STEP 2: PUT IN this line.
# wind = 0

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # STEP 1: TAKE OUT this line.
    height = height ____
    # STEP 1: PUT IN these 2 lines.  STEP 3: TAKE OUT these 2 lines.
    # if height ____ 150:
    #     height = height + 0.5
    # STEP 2: PUT IN this line.
    # wind = wind + ____
    # STEP 7: PUT IN these 4 lines.
    # if random.randint(1, 40) == ____:
    #     old = random.____(trees)
    #     old.x = random.randint(0, WIDTH)
    #     old.height = ____

    screen.fill(SKY)
    pygame.draw.rect(screen, GRASS, (0, 190, WIDTH, 210))
    # STEP 3: TAKE OUT this line.
    s = height / ____
    # STEP 2: PUT IN this line.  STEP 3: TAKE OUT this line.
    # lean = math.____(wind) * s / 2
    # STEP 3: TAKE OUT this line.
    pygame.draw.rect(screen, BARK, (x - s / 2, y - s * 2, s, s * 2))
    # STEP 2: TAKE OUT these 4 lines.
    pygame.draw.polygon(screen, GREEN, [
        (x - s * 3, y - s), (x, y - s * 7), (x + s * 3, y - s)])
    pygame.draw.polygon(screen, GREEN, [
        (x - s * 2, y - s * 5), (x, y - s * 10), (x + s * 2, y - s * 5)])
    # STEP 2: PUT IN these 4 lines.  STEP 3: TAKE OUT these 4 lines.
    # pygame.draw.polygon(screen, GREEN, [
    #     (x - s * 3, y - s), (x + ____, y - s * 7), (x + s * 3, y - s)])
    # pygame.draw.polygon(screen, GREEN, [
    #     (x - s * 2, y - s * 5), (x + ____ * 2, y - s * 10), (x + s * 2, y - s * 5)])
    # STEP 3: PUT IN these 3 lines.
    # for tree in trees:
    #     tree.____()
    #     tree.____()
    pygame.display.flip()
    clock.tick(60)
