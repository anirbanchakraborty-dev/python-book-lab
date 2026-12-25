"""Traces a count that is set back to 0 in every round."""

from tables import show

cards = [7, 3, 9, 6]
rows = []
for card in cards:
    count = 0
    rows.append(["Write down 0 as the count.", card, count])
    if card > 5:
        count = count + 1
        rows.append([f"{card} is more than 5, so add 1 to the count.", card, count])
    else:
        rows.append([f"{card} is not more than 5.", card, count])
rows.append(["Say the count.", card, count])
show(["Step", "Card", "Count"], rows)
