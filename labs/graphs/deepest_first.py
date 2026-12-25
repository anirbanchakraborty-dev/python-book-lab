"""Visits the stations deepest first, and shows the stack after each one."""

from fewest_stops import walk_back
from stations import LINKS, build
from tables import show


def deepest_first(graph, start):
    """Return where each station was reached from, and one row for each step."""
    came_from = {}
    stack = [(start, None)]
    rows = []
    while stack:
        station, before = stack.pop()
        if station in came_from:
            happened = "visited already"
        else:
            happened = f"visited from {before}" if before else "visited"
            came_from[station] = before
            for neighbor in graph[station]:
                if neighbor not in came_from:
                    stack.append((neighbor, station))
        names = [name for name, _ in stack]
        rows.append([len(rows) + 1, station, happened, ", ".join(names) or "empty"])
    return came_from, rows


came_from, rows = deepest_first(build(LINKS), "Harbor")
show(["Step", "Taken", "What happens", "Stack afterwards, top last"], rows)
print()
print("order:", ", ".join(came_from))
path = walk_back(came_from, "Airport")
print(f"way found: {' > '.join(path)}: {len(path) - 1} stops")
