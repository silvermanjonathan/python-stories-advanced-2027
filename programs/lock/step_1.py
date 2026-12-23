SECRET = "4703916"

tries = 0
guess = ""
while guess != SECRET:
    guess = str(tries).zfill(len(SECRET))
    tries = tries + 1

print(f"open: {guess} after {tries} tries")
