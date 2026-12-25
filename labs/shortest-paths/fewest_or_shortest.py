"""Compares the way with the fewest roads with the shortest way."""

from collections import deque

from distances import distances, walk_back
from towns import ROADS, build


def fewest_roads(towns, start):
    """Return the town each town is reached from, nearest first."""
    came_from = {start: None}
    waiting = deque([start])
    while waiting:
        town = waiting.popleft()
        for neighbor, _ in towns[town]:
            if neighbor not in came_from:
                came_from[neighbor] = town
                waiting.append(neighbor)
    return came_from


def length_of(towns, path):
    """Add up the lengths of the roads of a path."""
    return sum(dict(towns[a])[b] for a, b in zip(path, path[1:]))


towns = build(ROADS)
ways = {
    "fewest roads": walk_back(fewest_roads(towns, "Alder"), "Fern"),
    "shortest": walk_back(distances(towns, "Alder")[1], "Fern"),
}
for name, path in ways.items():
    print(f"{name}: {' > '.join(path)}")
    print(f"  {len(path) - 1} roads, {length_of(towns, path)} km")
