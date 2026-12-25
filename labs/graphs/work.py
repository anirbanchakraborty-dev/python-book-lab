"""Counts the steps of a visit to every crossing of a square town."""

from collections import deque

from stations import add_link
from tables import show


def square_town(side):
    """Return a graph of crossings, each linked to the next ones in both ways."""
    graph = {}
    for row in range(side):
        for column in range(side):
            if column + 1 < side:
                add_link(graph, (row, column), (row, column + 1))
            if row + 1 < side:
                add_link(graph, (row, column), (row + 1, column))
    return graph


def count_work(graph, start):
    """Return how many places are taken and how many links are looked at."""
    seen = {start}
    waiting = deque([start])
    taken = 0
    looks = 0
    while waiting:
        place = waiting.popleft()
        taken += 1
        for neighbor in graph[place]:
            looks += 1
            if neighbor not in seen:
                seen.add(neighbor)
                waiting.append(neighbor)
    return taken, looks


rows = []
for side in [10, 20, 40, 80]:
    town = square_town(side)
    links = sum(len(neighbors) for neighbors in town.values()) // 2
    taken, looks = count_work(town, (0, 0))
    rows.append([f"{len(town):,}", f"{links:,}", f"{taken:,}", f"{looks:,}"])
show(["Places", "Links", "Places taken", "Looks along a link"], rows)
