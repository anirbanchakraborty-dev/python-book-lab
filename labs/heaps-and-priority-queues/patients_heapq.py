"""Serves the same patients with heapq."""

import heapq

waiting = []
arrivals = [(3, "Anna"), (1, "Omar"), (4, "Leo"), (1, "Maya"), (2, "Rosa")]
for number, (urgency, name) in enumerate(arrivals, start=1):
    heapq.heappush(waiting, (urgency, number, name))
while waiting:
    urgency, number, name = heapq.heappop(waiting)
    print(f"{name}, urgency {urgency}, arrived as number {number}")
