MOVES = ["rock", "paper", "scissors", "lizard", "spock"]
BEATS = {
    "rock": ["scissors", "lizard"],
    "paper": ["rock", "spock"],
    "scissors": ["paper", "lizard"],
    "lizard": ["paper", "spock"],
    "spock": ["rock", "scisors"],
}


def winner(move1, move2):
    if move1 == move2:
        return "tie"
    elif move2 in BEATS[move1]:
        return "player 1"
    else:
        return "player 2"


def check():
    mistakes = 0
    for move1 in MOVES:
        for move2 in MOVES:
            one = winner(move1, move2)
            two = winner(move2, move1)
            if move1 != move2 and one == two:
                print(f"{move1} against {move2}: {one}, but swapped: {two}")
                mistakes = mistakes + 1
    return mistakes


print(f"mistakes: {check()}")
