"""Lists the stations that are at most two stops away."""

from collections import deque

from stations import LINKS, build


def within(graph, start, most):
    """Return the stops to each station that is near enough."""
    stops = {start: 0}
    waiting = deque([start])
    while waiting:
        station = waiting.popleft()
        if stops[station] == most:
            continue
        for neighbor in graph[station]:
            if neighbor not in stops:
                stops[neighbor] = stops[station] + 1
                waiting.append(neighbor)
    return stops


city = build(LINKS)
for start in ["Harbor", "Island"]:
    for station, count in within(city, start, 2).items():
        print(f"{start} to {station}: {count}")
