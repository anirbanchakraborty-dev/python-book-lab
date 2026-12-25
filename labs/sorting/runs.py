"""Finds the runs already in order and merges them, the idea in sorted()."""

from methods import merge


def find_runs(cards):
    """Cut the row wherever a card is smaller than the one before it."""
    runs = [[cards[0]]]
    for card in cards[1:]:
        if card < runs[-1][-1]:
            runs.append([card])
        else:
            runs[-1].append(card)
    return runs


def text(runs):
    return " | ".join(" ".join(str(card) for card in run) for run in runs)


for cards in [[2, 5, 7, 9, 1, 4, 8, 3, 6], [7, 2, 9, 4, 8, 1, 6, 3], [1, 2, 3, 4]]:
    runs = find_runs(cards)
    print("runs:  ", text(runs))
    while len(runs) > 1:
        pairs = [runs[i : i + 2] for i in range(0, len(runs), 2)]
        runs = [merge(*pair) if len(pair) == 2 else pair[0] for pair in pairs]
        print("merged:", text(runs))
    print()
