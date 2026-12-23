import pygame
import random

WIDTH = 500
HEIGHT = 700
SKY = (25, 25, 112)
SILVER = (192, 192, 192)
ORANGE = (255, 165, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
BALL_R = 10
GRAVITY = 0.2
KICK = 8
FLIP = 11
FLIPPER_Y = 640
GAP = 70
POINTS = 10


class Bumper:
    def __init__(self, x, y, radius):
        self.x = x
        self.y = y
        self.radius = radius
        self.flash = 0

    def draw(self):
        color = ORANGE
        if self.flash > 0:
            color = YELLOW
            self.flash = self.flash - 1
        pygame.draw.circle(screen, color, (self.x, self.y), self.radius)


class Ball:
    def __init__(self):
        self.x = random.randint(100, 400)
        self.y = 50
        self.speed_x = random.choice([-3, -2, 2, 3])
        self.speed_y = 0

    def move(self):
        self.speed_y = self.speed_y + GRAVITY
        self.x = self.x + self.speed_x
        self.y = self.y + self.speed_y

        if self.x < BALL_R:
            self.speed_x = abs(self.speed_x)
        if self.x > WIDTH - BALL_R:
            self.speed_x = -abs(self.speed_x)
        if self.y < BALL_R:
            self.speed_y = abs(self.speed_y)

    def touches(self, bumper):
        return distance(self.x, self.y, bumper.x, bumper.y) < BALL_R + bumper.radius

    def kick(self, bumper):
        gap = distance(self.x, self.y, bumper.x, bumper.y)
        self.speed_x = (self.x - bumper.x) / gap * KICK
        self.speed_y = (self.y - bumper.y) / gap * KICK

    def flip(self, keys):
        on_left = self.x < WIDTH / 2 - GAP / 2
        on_right = self.x > WIDTH / 2 + GAP / 2
        falling = self.speed_y > 0
        at_flipper = falling and self.y > FLIPPER_Y - BALL_R and self.y < FLIPPER_Y + BALL_R

        if at_flipper and on_left:
            self.speed_x = 2
            self.speed_y = -2
        if at_flipper and on_right:
            self.speed_x = -2
            self.speed_y = -2
        if at_flipper and on_left and keys[pygame.K_LEFT]:
            self.speed_x = random.randint(1, 4)
            self.speed_y = -FLIP
        if at_flipper and on_right and keys[pygame.K_RIGHT]:
            self.speed_x = -random.randint(1, 4)
            self.speed_y = -FLIP

    def draw(self):
        pygame.draw.circle(screen, SILVER, (self.x, self.y), BALL_R)


def distance(ax, ay, bx, by):
    return ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pinball")
clock = pygame.time.Clock()

bumpers = [Bumper(150, 250, 30), Bumper(350, 250, 30), Bumper(250, 140, 40), Bumper(250, 400, 25)]
score = 0
playing = 1
prize = 100
balls = [Ball(), Ball(), Ball()]

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    # update
    keys = pygame.key.get_pressed()
    in_play = []
    for ball in balls:
        ball.move()
        ball.flip(keys)

        for bumper in bumpers:
            if ball.touches(bumper):
                ball.kick(bumper)
                bumper.flash = 12
                score = score + POINTS
                print(f"Score: {score}")

        if ball.y < HEIGHT + BALL_R:
            in_play.append(ball)
    balls = in_play

    if score >= prize:
        balls.append(Ball())
        prize = prize + 100

    if len(balls) == 0 and playing:
        print("Game over")
        playing = 0

    # draw
    screen.fill(SKY)

    for bumper in bumpers:
        bumper.draw()

    left_tip = FLIPPER_Y + 15
    right_tip = FLIPPER_Y + 15
    if keys[pygame.K_LEFT]:
        left_tip = FLIPPER_Y - 15
    if keys[pygame.K_RIGHT]:
        right_tip = FLIPPER_Y - 15
    pygame.draw.line(screen, WHITE, (0, FLIPPER_Y), (WIDTH / 2 - GAP / 2, left_tip), 10)
    pygame.draw.line(screen, WHITE, (WIDTH, FLIPPER_Y), (WIDTH / 2 + GAP / 2, right_tip), 10)

    for ball in balls:
        ball.draw()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
