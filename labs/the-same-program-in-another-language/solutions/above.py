"""Counts the cards above a limit, translated from C."""


def above(cards: list[int], limit: int) -> int:
    """Return how many cards are more than the limit."""
    found = 0
    for card in cards:
        if card > limit:
            found += 1
    return found


cards = [5, 8, 2, 9, 4]
print("above 4:", above(cards, 4))
print("above 9:", above(cards, 9))
