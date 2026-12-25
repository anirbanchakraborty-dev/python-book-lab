"""Forgets which stations were visited, so the search has no end."""

from collections import deque

from stations import LINKS, build

graph = build(LINKS)
goal = "Island"
waiting = deque(["Harbor"])
taken = 0
while waiting:
    station = waiting.popleft()
    taken += 1
    if station == goal:
        print("found")
        break
    for neighbor in graph[station]:
        waiting.append(neighbor)
    if taken <= 6:
        print(f"{station} taken, waiting: {', '.join(waiting)}")
    if taken in (10, 100, 1000, 10000):
        print(f"{taken} taken, {len(waiting)} waiting")
    if taken == 10000:
        print("stopped by hand")
        break
