"""Checks whether equal cards keep the order in which they lay."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from methods import insertion_sort, merge_sort, quicksort, selection_sort  # noqa: E402


class Card:
    """A card that is compared by its number alone."""

    def __init__(self, number, letter):
        self.number = number
        self.letter = letter

    def __lt__(self, other):
        return self.number < other.number

    def __str__(self):
        return f"{self.number}{self.letter}"


def in_order(cards):
    """Say whether equal cards still have their letters in order."""
    pairs = zip(cards, cards[1:])
    return all(a.number < b.number or a.letter < b.letter for a, b in pairs)


def first_failure(method):
    """Return the first short row that a method mixes up, or None."""
    rows = [[]]
    for _ in range(5):
        rows = [[*row, number] for row in rows for number in [1, 2, 3]]
        for numbers in rows:
            cards = [Card(number, letter) for number, letter in zip(numbers, "abcde")]
            result = method(cards)
            if not in_order(result):
                return cards, result
    return None


for method in [selection_sort, insertion_sort, merge_sort, quicksort, sorted]:
    failure = first_failure(method)
    if failure is None:
        print(f"{method.__name__}: equal cards kept their order in every row tried")
    else:
        before, after = (" ".join(str(card) for card in row) for row in failure)
        print(f"{method.__name__}: {before} became {after}")
