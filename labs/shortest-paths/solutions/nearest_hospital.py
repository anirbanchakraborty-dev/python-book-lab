"""Finds the nearest hospital to every town in one search from all hospitals."""

import sys
from heapq import heappop, heappush
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from towns import ROADS, build  # noqa: E402


def nearest(towns, starts):
    """Return for each town the nearest start and the distance to it."""
    found = {}
    queue = []
    for start in starts:
        heappush(queue, (0, start, start))
    while queue:
        distance, town, start = heappop(queue)
        if town in found:
            continue
        found[town] = (start, distance)
        for neighbor, length in towns[town]:
            if neighbor not in found:
                heappush(queue, (distance + length, neighbor, start))
    return found


found = nearest(build(ROADS), ["Alder", "Fern"])
for town in sorted(found):
    hospital, distance = found[town]
    print(f"{town}: {hospital}, {distance} km")
