# Who beats whom: starter file
#
# Every ____ is a blank for you to fill in.
# START: fill in the blanks that have no # in front of them, and run the program.
# For each STEP, search this file for its number, such as STEP 1.
#   PUT IN:   select the lines and press Command and / (Control and / on Windows) to take the # away.
#             Then fill in the blanks.
#   TAKE OUT: delete the lines.
# Run the program after every step. The times show where each step is in the video.
#
# START   0:00 to 0:50  Write down every way that player 1 can win.
# STEP 1  1:01 to 1:02  Add a lizard to the list. Who wins against it?
# STEP 2  1:24 to 2:11  Put the rules in a dictionary.
# STEP 3  2:34 to 4:02  Give each move a list of the two moves it beats.
# STEP 4  4:54 to 5:32  Make the program check every pair for mistakes. It finds one that is already in the file.
# STEP 5  5:58 to 7:02  Put the moves in a circle and count the steps.

# STEP 1: TAKE OUT this line.
MOVES = ["rock", "paper", "scissors"]
# STEP 1: PUT IN this line.  STEP 2: TAKE OUT this line.
# MOVES = ["rock", "paper", "scissors", ____]
# STEP 2: PUT IN these 2 lines.  STEP 3: TAKE OUT these 2 lines.
# MOVES = ["rock", "paper", "scissors"]
# BEATS = {"rock": ____, "paper": ____, "scissors": ____}
# STEP 3: PUT IN these 8 lines.  STEP 5: TAKE OUT these 8 lines.
# MOVES = ["rock", "paper", "scissors", "lizard", "spock"]
# BEATS = {
#     "rock": ["scissors", "lizard"],
#     "paper": ["rock", ____],
#     "scissors": ["paper", "lizard"],
#     "lizard": ["paper", ____],
#     "spock": ["rock", "scisors"],
# }


# STEP 5: TAKE OUT these 3 lines.
def winner(move1, move2):
    if move1 == move2:
        return "tie"
    # STEP 2: TAKE OUT these 5 lines.
    elif move1 == "rock" and move2 == ____:
        return "player 1"
    elif move1 == "paper" and move2 == ____:
        return "player 1"
    elif move1 == "scissors" and move2 == ____:
    # STEP 2: PUT IN this line.  STEP 3: TAKE OUT this line.
    # elif ____[move1] == move2:
    # STEP 3: PUT IN this line.  STEP 5: TAKE OUT this line.
    # elif move2 ____ BEATS[move1]:
# STEP 5: PUT IN these 6 lines.
# MOVES = ["rock", "paper", "scissors", "spock", "lizard"]


# def winner(move1, move2):
#     steps = (MOVES.____(move1) - MOVES.index(move2)) % ____
#     if steps == ____:
#         return "tie"
#     elif steps == ____ or steps == ____:
        return "player 1"
    else:
        return "player 2"


# STEP 3: TAKE OUT these 3 lines.
for move1 in MOVES:
    for move2 in MOVES:
        print(f"{move1} against {move2}: {winner(move1, move2)}")
# STEP 3: PUT IN these 3 lines.  STEP 4: TAKE OUT these 3 lines.
# print(f"rock against lizard: {winner('rock', 'lizard')}")
# print(f"lizard against rock: {winner('lizard', 'rock')}")
# print(f"paper against spock: {winner('paper', 'spock')}")
# STEP 4: PUT IN these 11 lines.
# def check():
#     mistakes = ____
#     for move1 in MOVES:
#         for move2 in MOVES:
#             one = winner(____, ____)
#             two = winner(____, ____)
#             if move1 != move2 and one == two:
#                 print(f"{move1} against {move2}: {one}, but swapped: {two}")
#                 mistakes = mistakes ____
#     return ____


# print(f"mistakes: {check()}")
