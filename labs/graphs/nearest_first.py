"""Visits the stations nearest first, and shows the queue after each one."""

from collections import deque

from stations import LINKS, build
from tables import show


def nearest_first(graph, start):
    """Return the stops to each station, and one row for each step."""
    stops = {start: 0}
    waiting = deque([start])
    rows = []
    while waiting:
        station = waiting.popleft()
        new = []
        for neighbor in graph[station]:
            if neighbor not in stops:
                stops[neighbor] = stops[station] + 1
                waiting.append(neighbor)
                new.append(neighbor)
        rows.append(
            [
                len(rows) + 1,
                station,
                ", ".join(new) or "none",
                ", ".join(waiting) or "empty",
            ]
        )
    return stops, rows


stops, rows = nearest_first(build(LINKS), "Harbor")
show(["Step", "Taken", "New stations", "Queue afterwards"], rows)
print()
for station, count in stops.items():
    print(f"{station}: {count}")
