"""Counts the work of finding the nearest town by scanning and with a heap."""

import random
from heapq import heappop, heappush

from tables import show
from towns import build


def square_map(side):
    """Return a square of towns, with roads from 1 to 9 km between neighbors."""
    random.seed(69)
    roads = []
    for row in range(side):
        for column in range(side):
            if column + 1 < side:
                length = random.randint(1, 9)
                roads.append(((row, column), (row, column + 1), length))
            if row + 1 < side:
                length = random.randint(1, 9)
                roads.append(((row, column), (row + 1, column), length))
    return build(roads)


def scan(towns, start):
    """Return the distances, and how many waiting towns were looked at."""
    best = {start: 0}
    waiting = {start}
    finished = set()
    looks = 0
    while waiting:
        looks += len(waiting)
        town = min(waiting, key=lambda name: (best[name], name))
        waiting.remove(town)
        finished.add(town)
        for neighbor, length in towns[town]:
            longer = best[town] + length
            if neighbor not in finished and longer < best.get(neighbor, longer + 1):
                best[neighbor] = longer
                waiting.add(neighbor)
    return best, looks


class CountedEntry:
    """An entry of the priority queue that counts its comparisons."""

    comparisons = 0

    def __init__(self, distance, town):
        self.distance = distance
        self.town = town

    def __lt__(self, other):
        CountedEntry.comparisons += 1
        return (self.distance, self.town) < (other.distance, other.town)


def with_heap(towns, start):
    """Return the distances, the additions to the heap and its comparisons."""
    CountedEntry.comparisons = 0
    best = {start: 0}
    finished = set()
    queue = [CountedEntry(0, start)]
    added = 1
    while queue:
        entry = heappop(queue)
        if entry.town in finished:
            continue
        finished.add(entry.town)
        for neighbor, length in towns[entry.town]:
            longer = entry.distance + length
            if neighbor not in finished and longer < best.get(neighbor, longer + 1):
                best[neighbor] = longer
                heappush(queue, CountedEntry(longer, neighbor))
                added += 1
    return best, added, CountedEntry.comparisons


rows = []
for side in [10, 20, 40, 80]:
    towns = square_map(side)
    first, looks = scan(towns, (0, 0))
    second, added, comparisons = with_heap(towns, (0, 0))
    assert first == second
    rows.append([f"{number:,}" for number in (len(towns), looks, added, comparisons)])
show(
    ["Towns", "Looks by scanning", "Added to the heap", "Comparisons in the heap"], rows
)
