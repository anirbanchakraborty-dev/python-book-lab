"""Traces the method whose last line of the repetition lost its place."""

from tables import show

cards = [5, 8, 2, 9, 4]
rows = []

card = cards[0]
largest = card
rows.append(["the first card", card, "–", largest])
for number, card in enumerate(cards[1:], 1):
    answer = "yes" if card > largest else "no"
    largest = card
    rows.append([f"round {number}", card, answer, largest])

show(["After", "Card", "Is it more than the largest?", "Largest"], rows)
