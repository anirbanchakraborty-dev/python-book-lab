"""Chooses the most meetings for one room with three greedy rules."""

from itertools import combinations

MEETINGS = [
    ("budget", 9, 17),
    ("news", 9, 12),
    ("garden", 11, 13),
    ("music", 12, 15),
    ("travel", 15, 17),
    ("books", 16, 18),
]


def fits(first, second):
    """Say whether two meetings do not overlap."""
    return first[2] <= second[1] or second[2] <= first[1]


def choose(meetings, rule):
    """Take each meeting in the order of the rule if it still fits."""
    chosen = []
    for meeting in sorted(meetings, key=rule):
        if all(fits(meeting, other) for other in chosen):
            chosen.append(meeting)
    return chosen


def most(meetings):
    """Return the largest number of meetings that fit, by trying all groups."""
    for size in range(len(meetings), 0, -1):
        for group in combinations(meetings, size):
            if all(fits(a, b) for a, b in combinations(group, 2)):
                return size
    return 0


if __name__ == "__main__":
    rules = {
        "earliest start": lambda meeting: meeting[1],
        "shortest": lambda meeting: meeting[2] - meeting[1],
        "earliest end": lambda meeting: meeting[2],
    }
    for name, rule in rules.items():
        chosen = choose(MEETINGS, rule)
        print(f"{name}: {len(chosen)}, {', '.join(meeting[0] for meeting in chosen)}")
    print("every group tried:", most(MEETINGS))
