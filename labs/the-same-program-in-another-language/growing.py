"""Reads cards one at a time into a list that grows."""

cards = []
for card in [5, 8, 2, 9, 4]:
    cards.append(card)
    print("cards kept:", len(cards))
print("the last card:", cards[-1])
