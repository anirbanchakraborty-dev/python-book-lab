"""Shows, after each card, the cards seen so far and the largest."""

from tables import show

cards = [5, 8, 2, 9, 4]
largest = cards[0]
rows = []
for number, card in enumerate(cards, 1):
    if card > largest:
        largest = card
    seen = cards[:number]
    assert largest == max(seen)
    rows.append([", ".join(str(c) for c in seen), largest, len(cards) - number])
show(["Cards seen so far", "Largest", "Not yet looked at"], rows)
