"""Stops as soon as the goal is taken from the queue."""

import sys
from heapq import heappop, heappush
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from towns import ROADS, build  # noqa: E402


def distance_to(towns, start, goal):
    """Return the distance and the towns finished, or None if there is no way."""
    best = {start: 0}
    finished = []
    queue = [(0, start)]
    while queue:
        distance, town = heappop(queue)
        if town in finished:
            continue
        finished.append(town)
        if town == goal:
            return distance, finished
        for neighbor, length in towns[town]:
            longer = distance + length
            if neighbor not in finished and longer < best.get(neighbor, longer + 1):
                best[neighbor] = longer
                heappush(queue, (longer, neighbor))
    return None


towns = build(ROADS)
for goal in ["Birch", "Dell", "Fern"]:
    distance, finished = distance_to(towns, "Alder", goal)
    print(f"{goal}: {distance} km after finishing {', '.join(finished)}")
