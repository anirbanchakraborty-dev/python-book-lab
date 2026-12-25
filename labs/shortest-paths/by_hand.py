"""Works out the distances as on paper: one table row for each finished town."""

from tables import show
from towns import ROADS, build

towns = build(ROADS)
best = {"Alder": 0}
finished = []
rows = []
while len(finished) < len(best):
    waiting = [town for town in best if town not in finished]
    town = min(waiting, key=lambda name: best[name])
    finished.append(town)
    changed = []
    for neighbor, length in towns[town]:
        distance = best[town] + length
        if neighbor not in best or distance < best[neighbor]:
            best[neighbor] = distance
            changed.append(neighbor)
    cells = []
    for name in towns:
        mark = "*" if name in changed else " done" if name in finished else ""
        cells.append(f"{best[name]}{mark}" if name in best else "")
    rows.append([len(rows) + 1, town, *cells])
show(["Round", "Finished", *towns], rows)
print("* a shorter way was found in this round")
