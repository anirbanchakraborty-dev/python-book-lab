"""Puts tasks in an order in which each comes after the ones it needs."""

from collections import deque

NEEDS = {
    "eat": ["set the table", "cook"],
    "cook": ["chop", "heat the pan"],
    "chop": ["shop"],
    "heat the pan": [],
    "set the table": [],
    "shop": ["write a list"],
    "write a list": [],
}


def task_order(needs):
    """Return the tasks in order, or raise ValueError if some wait for ever."""
    left = {task: len(before) for task, before in needs.items()}
    allows = {task: [] for task in needs}
    for task, before in needs.items():
        for earlier in before:
            allows[earlier].append(task)
    ready = deque(task for task in needs if left[task] == 0)
    order = []
    while ready:
        task = ready.popleft()
        order.append(task)
        for later in allows[task]:
            left[later] -= 1
            if left[later] == 0:
                ready.append(later)
    if len(order) < len(needs):
        stuck = [task for task in needs if left[task] > 0]
        raise ValueError(f"these wait for each other: {', '.join(stuck)}")
    return order


for task in task_order(NEEDS):
    print(task)

try:
    task_order({"find the key": ["open the door"], "open the door": ["find the key"]})
except ValueError as error:
    print("Refused:", error)
