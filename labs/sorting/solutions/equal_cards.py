"""Repairs quicksort for a row in which many cards are equal."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from methods import quicksort  # noqa: E402


def three_groups(cards):
    """Sort by making three groups: smaller, equal and larger."""
    if len(cards) < 2:
        return list(cards)
    dividing = cards[len(cards) // 2]
    smaller = [card for card in cards if card < dividing]
    equal = [card for card in cards if card == dividing]
    larger = [card for card in cards if card > dividing]
    return three_groups(smaller) + equal + three_groups(larger)


print(three_groups([7, 2, 7, 4, 7, 1, 7, 3]))
same = [5] * 5000
try:
    quicksort(same)
except RecursionError as error:
    print("two groups, 5,000 equal cards:", type(error).__name__)
print("three groups, 5,000 equal cards:", three_groups(same) == same)
