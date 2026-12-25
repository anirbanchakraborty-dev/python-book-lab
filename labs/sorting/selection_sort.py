"""Sorts a row of cards by selection, and prints the row after each pass."""


def text(cards, done):
    """Show the row, with a bar after the cards that are in their place."""
    names = [str(card) for card in cards]
    return " ".join([*names[:done], "|", *names[done:]])


cards = [7, 2, 9, 4, 8, 1, 6, 3]
comparisons = 0
print("start: ", text(cards, 0))
for place in range(len(cards) - 1):
    smallest = place
    for other in range(place + 1, len(cards)):
        comparisons += 1
        if cards[other] < cards[smallest]:
            smallest = other
    cards[place], cards[smallest] = cards[smallest], cards[place]
    print(f"pass {place + 1}:", text(cards, place + 1), f"  comparisons {comparisons}")
