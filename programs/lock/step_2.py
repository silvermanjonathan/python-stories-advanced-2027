import random

SECRET = "4703916"
DIGITS = "0123456789"


def score(guess):
    hits = 0
    for i in range(len(SECRET)):
        if guess[i] == SECRET[i]:
            hits = hits + 1
    return hits


random.seed(1)
guess = "0000000"
tries = 1
while score(guess) < len(SECRET) and tries < 5000:
    spot = random.randrange(len(SECRET))
    guess = guess[:spot] + random.choice(DIGITS) + guess[spot + 1:]
    tries = tries + 1
    if tries % 1000 == 0:
        print(f"try {tries}: {guess} has {score(guess)} right")
