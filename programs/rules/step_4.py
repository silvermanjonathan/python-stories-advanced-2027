MOVES = ["rock", "paper", "scissors", "spock", "lizard"]


def winner(move1, move2):
    steps = (MOVES.index(move1) - MOVES.index(move2)) % 5
    if steps == 0:
        return "tie"
    elif steps == 1 or steps == 3:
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
