"""Traces the largest-card method, one row for each step that is carried out."""

from tables import show

cards = [5, 8, 2, 9, 4]
rows = []

card = cards[0]
rows.append(["Turn over the first card.", card, "–"])
largest = card
rows.append(["Write down its number as the largest.", card, largest])
for card in cards[1:]:
    rows.append(["Turn over the next card.", card, largest])
    if card > largest:
        rows.append([f"Is {card} more than {largest}? Yes.", card, largest])
        largest = card
        rows.append(["Write down its number as the largest.", card, largest])
    else:
        rows.append([f"Is {card} more than {largest}? No.", card, largest])
rows.append(["Say the largest.", card, largest])

show(["Step", "Card", "Largest"], rows)
