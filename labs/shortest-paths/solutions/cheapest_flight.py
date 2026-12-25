"""Finds the cheapest flights between invented airports."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from distances import distances, walk_back  # noqa: E402
from towns import build_one_way  # noqa: E402

FLIGHTS = [
    ("Northport", "Lakeside", 210),
    ("Northport", "Hillview", 60),
    ("Hillview", "Southbay", 45),
    ("Southbay", "Lakeside", 80),
    ("Hillview", "Lakeside", 140),
    ("Lakeside", "Northport", 95),
]

airports = build_one_way(FLIGHTS)
for start, goal in [("Northport", "Lakeside"), ("Lakeside", "Southbay")]:
    best, came_from = distances(airports, start)
    print(f"{start} to {goal}: {best[goal]}, {' > '.join(walk_back(came_from, goal))}")
