SECRET = "739"

tries = 0
for a in range(10):
    for b in range(10):
        for c in range(10):
            tries = tries + 1
            guess = f"{a}{b}{c}"
            if guess == SECRET:
                print(f"open: {guess} after {tries} tries")
