"""Finds the shortest way while a road is closed."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from distances import distances, walk_back  # noqa: E402
from towns import ROADS, build  # noqa: E402


def without(roads, closed):
    """Return the roads that do not join the two towns of a closed road."""
    return [road for road in roads if {road[0], road[1]} != set(closed)]


for closed in [None, ("Birch", "Cedar"), ("Dell", "Fern")]:
    roads = without(ROADS, closed) if closed else ROADS
    best, came_from = distances(build(roads), "Alder")
    name = f"{closed[0]} to {closed[1]} closed" if closed else "every road open"
    print(f"{name}: {best['Fern']} km, {' > '.join(walk_back(came_from, 'Fern'))}")
