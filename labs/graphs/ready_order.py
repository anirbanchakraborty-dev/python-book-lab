"""Orders tasks with graphlib, which comes with Python."""

from graphlib import CycleError, TopologicalSorter

needs = {
    "eat": ["set the table", "cook"],
    "cook": ["chop", "heat the pan"],
    "chop": ["shop"],
    "shop": ["write a list"],
}
order = list(TopologicalSorter(needs).static_order())
print(", ".join(order))
for task, before in needs.items():
    assert all(order.index(earlier) < order.index(task) for earlier in before)

try:
    circle = {"find the key": ["open the door"], "open the door": ["find the key"]}
    list(TopologicalSorter(circle).static_order())
except CycleError as error:
    print("Refused:", error)
