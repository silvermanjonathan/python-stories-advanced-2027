ALPHABET = "abcdefghijklmnopqrstuvwxyz"
CODED = "rsby oq scls"


def decode(message, keyword):
    out = ""
    i = 0
    for ch in message:
        if ch in ALPHABET:
            slot = ALPHABET.find(ch)
            key = ALPHABET.find(keyword[i % len(keyword)])
            out = out + ALPHABET[(slot - key) % 26]
            i = i + 1
        else:
            out = out + ch
    return out


tried = 0
for a in ALPHABET:
    for b in ALPHABET:
        for c in ALPHABET:
            tried = tried + 1
            message = decode(CODED, a + b + c)
            if "meet" in message:
                print(f"keyword {a + b + c}: {message}")
print(f"keywords tried: {tried}")
