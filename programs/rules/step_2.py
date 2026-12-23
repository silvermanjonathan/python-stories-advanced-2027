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


print(f"rock against lizard: {winner('rock', 'lizard')}")
print(f"lizard against rock: {winner('lizard', 'rock')}")
print(f"paper against spock: {winner('paper', 'spock')}")
