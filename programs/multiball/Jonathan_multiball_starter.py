# Pinball with objects: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:00  This is the finished pinball program. There is nothing to fill in. Run it and play.
# STEP 1  0:29 to 1:22  Turn on a light when the ball hits a bumper.
# STEP 2  2:21 to 3:31  Write one plan for a bumper, so each one has its own light.
# STEP 3  4:08 to 6:08  Write one plan for a ball. The game plays the same as before.
# STEP 4  6:34 to 6:54  Put the ball in a list three times. Watch how fast it goes.
# STEP 5  7:20 to 7:53  Make a different ball for each place in the list.
# STEP 6  8:26 to 9:18  Keep only the balls that are still on the table.
# STEP 7  9:46 to 10:30  Add a new ball for every 100 points.

import pygame
import random

WIDTH = 500
HEIGHT = 700
SKY = (25, 25, 112)
SILVER = (192, 192, 192)
ORANGE = (255, 165, 0)
WHITE = (255, 255, 255)
# STEP 1: PUT IN this line.
# YELLOW = (255, 255, 0)
BALL_R = 10
GRAVITY = 0.2
KICK = 8
FLIP = 11
FLIPPER_Y = 640
GAP = 70
POINTS = 10

# STEP 3: TAKE OUT these 4 lines.
X = 0
Y = 1
SPEED_X = 2
SPEED_Y = 3
# STEP 2: TAKE OUT this line.
RADIUS = 2


# STEP 2: PUT IN these 12 lines.
# class ____:
#     def __init__(self, x, y, radius):
#         self.x = x
#         self.y = y
#         self.radius = ____
#         ____.flash = 0

#     def draw(self):
#         color = ORANGE
#         if self.flash > 0:
#             color = YELLOW
#             self.flash = self.flash - 1
#         pygame.draw.circle(screen, color, (self.x, self.y), self.radius)


# STEP 3: PUT IN these 41 lines.
# class ____:
#     def __init__(self):
#         self.x = random.randint(100, 400)
#         self.y = 50
#         self.speed_x = random.choice([-3, -2, 2, 3])
#         self.speed_y = 0

#     def move(self):
#         self.speed_y = self.speed_y + ____
#         self.x = self.x + self.speed_x
#         self.y = self.y + self.speed_y

#         if self.x < BALL_R:
#             self.speed_x = abs(self.speed_x)
#         if self.x > WIDTH - BALL_R:
#             self.speed_x = -abs(self.speed_x)
#         if self.y < BALL_R:
#             self.speed_y = abs(self.speed_y)

#     def touches(self, bumper):
#         return distance(self.x, self.y, bumper.x, bumper.y) < BALL_R + bumper.radius

#     def kick(self, bumper):
#         gap = distance(self.x, self.y, bumper.x, bumper.y)
#         self.speed_x = (self.x - bumper.x) / gap * KICK
#         self.speed_y = (self.y - bumper.y) / gap * KICK

#     def flip(self, keys):
#         on_left = self.x < WIDTH / 2 - GAP / 2
#         on_right = self.x > WIDTH / 2 + GAP / 2
#         falling = self.speed_y > 0
#         at_flipper = falling and self.y > FLIPPER_Y - BALL_R and self.y < FLIPPER_Y + BALL_R

#         if at_flipper and on_left:
#             self.speed_x = 2
#             self.speed_y = -2
#         if at_flipper and on_right:
#             self.speed_x = -2
#             self.speed_y = -2
#         if at_flipper and on_left and keys[pygame.K_LEFT]:
#             self.speed_x = random.randint(1, 4)
#             self.speed_y = -FLIP
#         if at_flipper and on_right and keys[pygame.K_RIGHT]:
#             self.speed_x = -random.randint(1, 4)
#             self.speed_y = -FLIP

#     def draw(self):
#         pygame.draw.circle(screen, SILVER, (self.x, self.y), BALL_R)


def distance(ax, ay, bx, by):
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5


# STEP 3: TAKE OUT these 5 lines.
def new_ball():
    ball[X] = random.randint(100, 400)
    ball[Y] = 50
    ball[SPEED_X] = random.choice([-3, -2, 2, 3])
    ball[SPEED_Y] = 0


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pinball")
clock = pygame.time.Clock()

# STEP 3: TAKE OUT this line.
ball = [0, 0, 0, 0]
# STEP 3: PUT IN this line.  STEP 5: TAKE OUT this line.
# ball = ____()
# STEP 2: TAKE OUT this line.
bumpers = [[150, 250, 30], [350, 250, 30], [250, 140, 40], [250, 400, 25]]
# STEP 2: PUT IN this line.
# bumpers = [Bumper(150, 250, 30), Bumper(350, 250, 30), Bumper(250, 140, 40), Bumper(250, 400, 25)]
score = 0
# STEP 6: PUT IN this line.
# playing = 1
# STEP 7: PUT IN this line.
# prize = ____
# STEP 4: TAKE OUT this line.
balls = 3
# STEP 4: PUT IN this line.  STEP 5: TAKE OUT this line.
# balls = [____, ____, ____]
# STEP 5: PUT IN this line.
# balls = [____, ____, ____]
# STEP 1: PUT IN this line.  STEP 2: TAKE OUT this line.
# flash = ____
# STEP 3: TAKE OUT this line.
new_ball()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    keys = pygame.key.get_pressed()
    # STEP 6: PUT IN this line.
    # in_play = ____
    # STEP 3: TAKE OUT these 10 lines.
    ball[SPEED_Y] = ball[SPEED_Y] + GRAVITY
    ball[X] = ball[X] + ball[SPEED_X]
    ball[Y] = ball[Y] + ball[SPEED_Y]

    if ball[X] < BALL_R:
        ball[SPEED_X] = abs(ball[SPEED_X])
    if ball[X] > WIDTH - BALL_R:
        ball[SPEED_X] = -abs(ball[SPEED_X])
    if ball[Y] < BALL_R:
        ball[SPEED_Y] = abs(ball[SPEED_Y])

    for bumper in bumpers:
        # STEP 2: TAKE OUT these 4 lines.
        gap = distance(ball[X], ball[Y], bumper[X], bumper[Y])
        if gap < BALL_R + bumper[RADIUS]:
            ball[SPEED_X] = (ball[X] - bumper[X]) / gap * KICK
            ball[SPEED_Y] = (ball[Y] - bumper[Y]) / gap * KICK
            # STEP 1: PUT IN this line.  STEP 2: TAKE OUT this line.
            # flash = ____
        # STEP 2: PUT IN these 4 lines.  STEP 3: TAKE OUT these 4 lines.
        # gap = distance(ball[X], ball[Y], bumper.x, bumper.y)
        # if gap < BALL_R + bumper.radius:
        #     ball[SPEED_X] = (ball[X] - bumper.x) / gap * KICK
        #     ball[SPEED_Y] = (ball[Y] - bumper.y) / gap * KICK
    # STEP 3: PUT IN these 4 lines.  STEP 4: TAKE OUT these 4 lines.
    # ball.____()

    # for bumper in bumpers:
    #     if ball.touches(bumper):
    #         ball.____(bumper)
            # STEP 2: PUT IN this line.  STEP 4: TAKE OUT this line.
            # bumper.____ = 12
            # STEP 4: TAKE OUT these 2 lines.
            score = score + POINTS
            print(f"Score: {score}")

    # STEP 3: TAKE OUT these 17 lines.
    on_left = ball[X] < WIDTH / 2 - GAP / 2
    on_right = ball[X] > WIDTH / 2 + GAP / 2
    falling = ball[SPEED_Y] > 0
    at_flipper = falling and ball[Y] > FLIPPER_Y - BALL_R and ball[Y] < FLIPPER_Y + BALL_R

    if at_flipper and on_left:
        ball[SPEED_X] = 2
        ball[SPEED_Y] = -2
    if at_flipper and on_right:
        ball[SPEED_X] = -2
        ball[SPEED_Y] = -2
    if at_flipper and on_left and keys[pygame.K_LEFT]:
        ball[SPEED_X] = random.randint(1, 4)
        ball[SPEED_Y] = -FLIP
    if at_flipper and on_right and keys[pygame.K_RIGHT]:
        ball[SPEED_X] = -random.randint(1, 4)
        ball[SPEED_Y] = -FLIP

    if ball[Y] > HEIGHT + BALL_R:
    # STEP 3: PUT IN these 2 lines.  STEP 4: TAKE OUT these 2 lines.
    # ball.____(keys)

    # if ball.y > HEIGHT + BALL_R:
        # STEP 4: TAKE OUT these 4 lines.
        balls = balls - 1
        print(f"Balls left: {balls}")
        if balls == 0:
            print("Game over")
    # STEP 3: TAKE OUT these 4 lines.
        new_ball()
    if balls == 0:
        ball[Y] = -100
        ball[SPEED_Y] = 0
    # STEP 3: PUT IN these 4 lines.  STEP 4: TAKE OUT these 4 lines.
    #     ball = Ball()
    # if balls == 0:
    #     ball.y = -100
    #     ball.speed_y = 0
    # STEP 4: PUT IN these 9 lines.
    # for ball in ____:
    #     ball.move()
    #     ball.flip(keys)

    #     for bumper in bumpers:
    #         if ball.touches(bumper):
    #             ball.kick(bumper)
    #             bumper.flash = 12
    #             score = score + POINTS
    #             print(f"Score: {score}")

    # STEP 6: PUT IN these 3 lines.
    #     if ball.y < HEIGHT + BALL_R:
    #         in_play.____(ball)
    # balls = ____

    # STEP 7: PUT IN these 3 lines.
    # if score ____ prize:
    #     balls.append(____)
    #     prize = prize + 100

    # STEP 6: PUT IN these 3 lines.
    # if len(balls) == ____ and playing:
    #     print("Game over")
    #     playing = 0

    # draw
    screen.fill(SKY)

    # STEP 1: TAKE OUT these 2 lines.
    for bumper in bumpers:
        pygame.draw.circle(screen, ORANGE, (bumper[X], bumper[Y]), bumper[RADIUS])
    # STEP 1: PUT IN these 6 lines.  STEP 2: TAKE OUT these 6 lines.
    # color = ORANGE
    # if flash ____ 0:
    #     color = ____
    #     flash = flash ____
    # for bumper in bumpers:
    #     pygame.draw.circle(screen, color, (bumper[X], bumper[Y]), bumper[RADIUS])
    # STEP 2: PUT IN these 2 lines.
    # for bumper in bumpers:
    #     bumper.____()

    left_tip = FLIPPER_Y + 15
    right_tip = FLIPPER_Y + 15
    if keys[pygame.K_LEFT]:
        left_tip = FLIPPER_Y - 15
    if keys[pygame.K_RIGHT]:
        right_tip = FLIPPER_Y - 15
    pygame.draw.line(screen, WHITE, (0, FLIPPER_Y), (WIDTH / 2 - GAP / 2, left_tip), 10)
    pygame.draw.line(screen, WHITE, (WIDTH, FLIPPER_Y), (WIDTH / 2 + GAP / 2, right_tip), 10)

    # STEP 3: TAKE OUT this line.
    pygame.draw.circle(screen, SILVER, (ball[X], ball[Y]), BALL_R)
    # STEP 3: PUT IN this line.  STEP 4: TAKE OUT this line.
    # ball.draw()
    # STEP 4: PUT IN these 2 lines.
    # for ball in balls:
    #     ball.draw()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
