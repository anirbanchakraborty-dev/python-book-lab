"""Says whether the cards are in order, translated from C."""


def in_order(cards: list[int]) -> bool:
    """Return True if no card is more than the one after it."""
    for i in range(len(cards) - 1):
        if cards[i] > cards[i + 1]:
            return False
    return True


for cards in [[5, 8, 2, 9, 4], [2, 4, 5, 8, 9]]:
    print("in order" if in_order(cards) else "not in order")
