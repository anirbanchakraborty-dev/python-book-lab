"""Finds the largest card three times, first as a C program would."""

cards = [5, 8, 2, 9, 4]

count = len(cards)
largest = cards[0]
i = 1
while (i < count):
    if (cards[i] > largest):
        largest = cards[i]
    i = i + 1
print("as in C:", largest)

largest = cards[0]
for card in cards[1:]:
    if card > largest:
        largest = card
print("as in Python:", largest)

print("with what Python has:", max(cards))
