"""Refuses a negative length, and shows another method that allows one."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from distances import distances  # noqa: E402
from towns import build_one_way  # noqa: E402

PATHS = [
    ("Start", "Bridge", 2),
    ("Start", "Cave", 5),
    ("Cave", "Bridge", -4),
    ("Bridge", "Tower", 3),
]


def checked_distances(links, start):
    """Return the distances, or raise ValueError for a negative length."""
    for first, second, length in links:
        if length < 0:
            raise ValueError(f"{first} to {second} has the negative length {length}")
    return distances(build_one_way(links), start)[0]


def in_rounds(links, start):
    """Try every link again until a whole round changes nothing."""
    best = {start: 0}
    places = {place for link in links for place in link[:2]}
    for number in range(1, len(places) + 1):
        changed = False
        for first, second, length in links:
            if first in best:
                longer = best[first] + length
                if second not in best or longer < best[second]:
                    best[second] = longer
                    changed = True
        print(f"round {number}: {best}")
        if not changed:
            return best
    raise ValueError("a circle of links gets shorter each time round")


try:
    checked_distances(PATHS, "Start")
except ValueError as error:
    print("Refused:", error)

print("Tower:", in_rounds(PATHS, "Start")["Tower"])

try:
    in_rounds([("Start", "Cave", 1), ("Cave", "Start", -2)], "Start")
except ValueError as error:
    print("Refused:", error)
