# Rock Paper Scissors

A command-line Rock Paper Scissors game in Python. Play best of 5 against the computer, then choose a rematch.

## How to run it
Requirements: Python 3.10 or newer.
```
python rps.py
```

## How to play
- Type `rock`, `paper` or `scissors`, or just `r`, `p` or `s` (any letter case).
- Invalid input is refused and you are asked again.
- Best of 5 means the first to win 3 rounds wins the match. Draws are replayed, so a match can last more than 5 rounds.
- The score is shown after every round. After the match you can type `y` for a rematch.
- The computer picks its move with `random.choice` every round. The winner is decided with a `BEATS` dictionary, not a chain of if statements.

## Tests
```
python -m unittest -v
```
```
Ran 8 tests in 0.002s

OK
```
The tests cover all 9 combinations, typed input, the `BEATS` table, the fairness of the computer (6000 moves) and the best-of-5 score.

## Sample game
```
=== Rock Paper Scissors (first to 3 wins) ===

Rock, paper or scissors? r
Round 1: you chose rock, computer chose rock.
Draw! Play again.
Score: you 0 - 0 computer

Rock, paper or scissors? x
Invalid choice. Type rock, paper or scissors (or r, p, s).
Rock, paper or scissors? p
Round 2: you chose paper, computer chose paper.
Draw! Play again.
Score: you 0 - 0 computer

Rock, paper or scissors? s
Round 3: you chose scissors, computer chose rock.
Computer wins this round!
Score: you 0 - 1 computer

Rock, paper or scissors? paper
Round 4: you chose paper, computer chose scissors.
Computer wins this round!
Score: you 0 - 2 computer

Rock, paper or scissors? s
Round 5: you chose scissors, computer chose paper.
You win this round!
Score: you 1 - 2 computer

Rock, paper or scissors? rock
Round 6: you chose rock, computer chose paper.
Computer wins this round!
Score: you 1 - 3 computer

Computer wins the match!

Rematch? (y/n): n
Thanks for playing!
```

## What I learned
- A dictionary of what beats what is simpler than many if statements.
- `random.choice` gives fair random moves, and tests can check this over thousands of rounds.
- Keeping input handling in its own function makes the game easy to test.
