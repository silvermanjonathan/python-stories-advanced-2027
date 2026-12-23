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
while score(guess) < len(SECRET):
    spot = random.randrange(len(SECRET))
    new_guess = guess[:spot] + random.choice(DIGITS) + guess[spot + 1:]
    tries = tries + 1
    if score(new_guess) > score(guess):
        guess = new_guess
        print(f"try {tries}: {guess} has {score(guess)} right")
