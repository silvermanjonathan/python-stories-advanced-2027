# Lock: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 1:02  Try every number with three loops.
# STEP 1  1:30 to 2:25  Use one loop that counts up from 0.
# STEP 2  2:46 to 4:18  Let the lock tell you how many digits are right.
# STEP 3  4:40 to 5:26  Keep a change only when it makes the guess better.
# STEP 4  5:56 to 7:15  Go through the places in order, one digit at a time.

# STEP 1: TAKE OUT these 9 lines.
SECRET = "739"

tries = 0
for a in range(____):
    for b in range(10):
        for c in range(10):
            tries = tries ____
            guess = f"{a}{b}{c}"
            if guess ____ SECRET:
                print(f"open: {guess} after {tries} tries")
# STEP 2: PUT IN this line.  STEP 4: TAKE OUT this line.
# import random

# STEP 1: PUT IN this line.
# SECRET = "4703916"
# STEP 2: PUT IN this line.
# DIGITS = "0123456789"

# STEP 1: PUT IN these 6 lines.  STEP 2: TAKE OUT these 6 lines.
# tries = 0
# guess = ""
# while guess ____ SECRET:
#     guess = str(tries).zfill(____(SECRET))
#     tries = tries + 1

# print(f"open: {guess} after {tries} tries")

# STEP 2: PUT IN these 6 lines.
# def score(guess):
#     hits = ____
#     for i in range(len(SECRET)):
#         if guess[i] == SECRET[____]:
#             hits = hits + 1
#     return ____


# STEP 2: PUT IN this line.  STEP 4: TAKE OUT this line.
# random.seed(1)
# STEP 2: PUT IN these 2 lines.
# guess = "0000000"
# tries = 1
# STEP 2: PUT IN these 6 lines.  STEP 3: TAKE OUT these 6 lines.
# while score(guess) < len(SECRET) and tries < 5000:
#     spot = random.randrange(len(SECRET))
#     guess = guess[:____] + random.choice(DIGITS) + guess[spot + 1:]
#     tries = tries + 1
#     if tries % 1000 == 0:
#         print(f"try {tries}: {guess} has {score(guess)} right")
# STEP 3: PUT IN these 7 lines.  STEP 4: TAKE OUT these 7 lines.
# while score(guess) < len(SECRET):
#     spot = random.randrange(len(SECRET))
#     ____ = guess[:spot] + random.choice(DIGITS) + guess[spot + 1:]
#     tries = tries + 1
#     if score(new_guess) ____ score(guess):
#         guess = ____
#         print(f"try {tries}: {guess} has {score(guess)} right")
# STEP 4: PUT IN these 10 lines.
# for spot in range(len(SECRET)):
#     best = guess
#     digit = ____
#     while digit < ____ and score(best) == score(guess):
#         best = guess[:spot] + DIGITS[digit] + guess[spot + 1:]
#         digit = digit ____
#         tries = tries + 1
#     if score(best) > score(guess):
#         guess = ____
#     print(f"try {tries}: {guess} has {score(guess)} right")
