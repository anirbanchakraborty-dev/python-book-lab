"""Sorts a row of cards by quicksort, with the last card dividing each part."""


def text(cards):
    return " ".join(str(card) for card in cards)


def divide(cards, low, high):
    """Put the last card between the smaller and the other cards of a part."""
    dividing = cards[high]
    border = low
    for place in range(low, high):
        if cards[place] < dividing:
            cards[place], cards[border] = cards[border], cards[place]
            border += 1
    cards[high], cards[border] = cards[border], cards[high]
    return border


def quicksort(cards, low, high):
    """Sort the cards from low to high in place, and return the comparisons."""
    if low >= high:
        return 0
    before = text(cards[low : high + 1])
    border = divide(cards, low, high)
    small, large = text(cards[low:border]), text(cards[border + 1 : high + 1])
    print(
        f"{before:<16} divided by {cards[border]}: [{small}] {cards[border]} [{large}]"
    )
    print(f"{'':<16} the row: {text(cards)}")
    first = quicksort(cards, low, border - 1)
    second = quicksort(cards, border + 1, high)
    return high - low + first + second


cards = [7, 2, 9, 4, 8, 1, 6, 3]
comparisons = quicksort(cards, 0, len(cards) - 1)
print("sorted:", text(cards))
print("comparisons:", comparisons)
