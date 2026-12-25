"""Sorts a row of cards by insertion, as a hand of cards is often sorted."""


def text(cards, done):
    """Show the row, with a bar after the cards that are in order."""
    names = [str(card) for card in cards]
    return " ".join([*names[:done], "|", *names[done:]])


cards = [7, 2, 9, 4, 8, 1, 6, 3]
comparisons = 0
moves = 0
print("start: ", text(cards, 1))
for number in range(1, len(cards)):
    card = cards[number]
    place = number
    while place > 0:
        comparisons += 1
        if not card < cards[place - 1]:
            break
        cards[place] = cards[place - 1]
        moves += 1
        place -= 1
    cards[place] = card
    counts = (
        f"  {card} goes to position {place}, comparisons {comparisons}, moves {moves}"
    )
    print(f"pass {number}:", text(cards, number + 1), counts)
