"""Remembers the stations that have joined the queue, so the search ends."""

from collections import deque

from stations import LINKS, build

graph = build(LINKS)
goal = "Island"
seen = {"Harbor"}
waiting = deque(["Harbor"])
taken = 0
found = False
while waiting and not found:
    station = waiting.popleft()
    taken += 1
    found = station == goal
    for neighbor in graph[station]:
        if neighbor not in seen:
            seen.add(neighbor)
            waiting.append(neighbor)
print(f"{taken} taken, {len(waiting)} waiting, found: {found}")
