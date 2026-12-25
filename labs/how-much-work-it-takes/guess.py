"""Guesses a number from 1 to 100 by halving, and finds the worst case."""

from tables import show


def guesses(wanted, highest):
    low = 1
    high = highest
    rows = []
    guess = (low + high) // 2
    while guess != wanted:
        possible = [f"{low} to {high}", high - low + 1]
        if guess < wanted:
            rows.append([len(rows) + 1, *possible, guess, "too low"])
            low = guess + 1
        else:
            rows.append([len(rows) + 1, *possible, guess, "too high"])
            high = guess - 1
        guess = (low + high) // 2
    rows.append([len(rows) + 1, f"{low} to {high}", high - low + 1, guess, "right"])
    return rows


show(["Guess", "Possible numbers", "How many", "Number said", "Answer"], guesses(71, 100))
print()
counts = [len(guesses(wanted, 100)) for wanted in range(1, 101)]
print("the most guesses needed for any number from 1 to 100:", max(counts))
