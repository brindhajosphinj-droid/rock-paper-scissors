"""Rock Paper Scissors against the computer (best of 5: first to 3 round wins).

Run the game:   python rps.py
Run the tests:  python -m unittest -v test_rps
"""
import random

MOVES = ("rock", "paper", "scissors")

# What each move beats. One dictionary replaces a long chain of if statements.
BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}

SHORT = {"r": "rock", "p": "paper", "s": "scissors"}


def normalize(text):
    """Returns "rock", "paper" or "scissors" for r/p/s or the full word (any case), else None."""
    text = text.strip().lower()
    if text in SHORT:
        return SHORT[text]
    if text in MOVES:
        return text
    return None


def computer_move():
    """The computer's move, chosen at random every round."""
    return random.choice(MOVES)


def decide(player, computer):
    """Returns "draw", "player" or "computer"."""
    if player == computer:
        return "draw"
    return "player" if BEATS[player] == computer else "computer"


def ask_move():
    """Asks until the player types a valid move."""
    while True:
        move = normalize(input("Rock, paper or scissors? "))
        if move is not None:
            return move
        print("Invalid choice. Type rock, paper or scissors (or r, p, s).")


def play_match(wins_needed=3):
    """Plays rounds until someone has wins_needed wins (draws are replayed).
    Returns "player" or "computer"."""
    score = {"player": 0, "computer": 0}
    round_number = 0
    while max(score.values()) < wins_needed:
        player = ask_move()
        computer = computer_move()
        result = decide(player, computer)
        round_number += 1
        print(f"Round {round_number}: you chose {player}, computer chose {computer}.")
        if result == "draw":
            print("Draw! Play again.")
        else:
            score[result] += 1
            print("You win this round!" if result == "player" else "Computer wins this round!")
        print(f"Score: you {score['player']} - {score['computer']} computer\n")
    winner = "player" if score["player"] > score["computer"] else "computer"
    print("You win the match!" if winner == "player" else "Computer wins the match!")
    return winner


def main():
    print("=== Rock Paper Scissors (first to 3 wins) ===\n")
    try:
        while True:
            play_match()
            if input("\nRematch? (y/n): ").strip().lower() != "y":
                break
            print()
    except (KeyboardInterrupt, EOFError):
        print()
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
