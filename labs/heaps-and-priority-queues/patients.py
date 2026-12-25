"""Serves hospital patients by urgency, 1 before 2, and then by arrival."""

from heap import Heap

waiting = Heap()
arrivals = [(3, "Anna"), (1, "Omar"), (4, "Leo"), (1, "Maya"), (2, "Rosa")]
for number, (urgency, name) in enumerate(arrivals, start=1):
    waiting.add((urgency, number, name))
    print(f"{name} arrives with urgency {urgency}, next is {waiting.items[0][2]}")
print()
while waiting:
    urgency, number, name = waiting.take()
    print(f"{name}, urgency {urgency}, arrived as number {number}")
