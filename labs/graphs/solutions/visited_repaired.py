"""Remembers the stations that have joined the queue, so the search ends."""

import sys
from collections import deque
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from stations import LINKS, build  # noqa: E402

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
