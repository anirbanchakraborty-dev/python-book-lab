"""Tries three methods for the largest card on several rows."""

from tables import show


def compare_each(cards):
    largest = cards[0]
    for card in cards[1:]:
        if card > largest:
            largest = card
    return largest


def start_at_zero(cards):
    largest = 0
    for card in cards:
        if card > largest:
            largest = card
    return largest


def stop_early(cards):
    largest = cards[0]
    position = 1
    while position < len(cards) - 1:
        if cards[position] > largest:
            largest = cards[position]
        position = position + 1
    return largest


tests = [
    ("the first example", [5, 8, 2, 9, 4]),
    ("one card", [7]),
    ("equal cards", [6, 6, 6]),
    ("largest first", [9, 4, 1]),
    ("largest last", [1, 4, 9]),
    ("all below zero", [-5, -2, -8]),
]
rows = []
for name, cards in tests:
    shown = ", ".join(str(card) for card in cards)
    results = [method(cards) for method in (compare_each, start_at_zero, stop_early)]
    rows.append([name, shown, max(cards), *results])
show(["Row", "Cards", "Right answer", "First", "Second", "Third"], rows)
