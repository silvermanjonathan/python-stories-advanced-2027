SECRET = "4703916"
DIGITS = "0123456789"


def score(guess):
    hits = 0
    for i in range(len(SECRET)):
        if guess[i] == SECRET[i]:
            hits = hits + 1
    return hits


guess = "0000000"
tries = 1
for spot in range(len(SECRET)):
    best = guess
    digit = 1
    while digit < 10 and score(best) == score(guess):
        best = guess[:spot] + DIGITS[digit] + guess[spot + 1:]
        digit = digit + 1
        tries = tries + 1
    if score(best) > score(guess):
        guess = best
    print(f"try {tries}: {guess} has {score(guess)} right")
