"""Shows the priority queue after each town that is taken from it."""

from heapq import heappop, heappush

from tables import show
from towns import ROADS, build

towns = build(ROADS)
best = {"Alder": 0}
finished = set()
queue = [(0, "Alder")]
rows = []
while queue:
    distance, town = heappop(queue)
    if town in finished:
        happened = "finished before, left out"
    else:
        finished.add(town)
        added = []
        for neighbor, length in towns[town]:
            longer = distance + length
            if neighbor not in finished and (
                neighbor not in best or longer < best[neighbor]
            ):
                best[neighbor] = longer
                heappush(queue, (longer, neighbor))
                added.append(f"{neighbor} {longer}")
        happened = f"adds {', '.join(added)}" if added else "nothing shorter"
    waiting = ", ".join(f"{name} {length}" for length, name in sorted(queue))
    rows.append([len(rows) + 1, f"{town} {distance}", happened, waiting or "empty"])
show(["Step", "Taken", "What happens", "Waiting, nearest first"], rows)
