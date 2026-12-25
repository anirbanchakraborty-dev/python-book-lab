"""Finds the largest card, seeing one card at a time."""

cards = [5, 8, 2, 6]

card = cards[0]
largest = card
position = 1
while position < len(cards):
    card = cards[position]
    if card > largest:
        largest = card
    position = position + 1
print("The largest is", largest)
