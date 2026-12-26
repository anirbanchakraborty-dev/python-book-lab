"""Finds the largest card."""


def largest_card(cards: list[int]) -> int:
    """Return the largest number on the cards."""
    largest = cards[0]
    for card in cards[1:]:
        if card > largest:
            largest = card
    return largest


if __name__ == "__main__":
    cards = [5, 8, 2, 9, 4]
    print("largest:", largest_card(cards))
