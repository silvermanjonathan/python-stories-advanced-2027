MOVES = ["rock", "paper", "scissors"]
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


def winner(move1, move2):
    if move1 == move2:
        return "tie"
    elif BEATS[move1] == move2:
        return "player 1"
    else:
        return "player 2"


for move1 in MOVES:
    for move2 in MOVES:
        print(f"{move1} against {move2}: {winner(move1, move2)}")
