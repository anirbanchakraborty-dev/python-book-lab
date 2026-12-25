"""Finds names among twelve contacts kept in three arrangements."""

from tables import show

row = ["Maya", "Ben", "Ivan", "Ada", "Grace", "Dev",
       "Mira", "Cleo", "Jun", "Farid", "Eva", "Hana"]  # fmt: skip
in_order = sorted(row)
boxes = {}
for name in in_order:
    boxes.setdefault(name[0], []).append(name)


def from_the_start(names, wanted):
    looks = 0
    for name in names:
        looks = looks + 1
        if name == wanted:
            break
    return looks


def from_the_middle(names, wanted):
    looks = 0
    low = 0
    high = len(names) - 1
    while low <= high:
        middle = (low + high) // 2
        looks = looks + 1
        if names[middle] == wanted:
            break
        if names[middle] < wanted:
            low = middle + 1
        else:
            high = middle - 1
    return looks


def looks_for(wanted):
    return [
        from_the_start(row, wanted),
        from_the_middle(in_order, wanted),
        from_the_start(boxes.get(wanted[0], []), wanted),
    ]


rows = [[name, *looks_for(name)] for name in ["Hana", "Mira", "Zoe"]]
totals = [sum(column) for column in zip(*(looks_for(name) for name in row))]
rows.append(["all twelve, one after another", *totals])
show(["Looking for", "Row as written", "Alphabetical row", "Letter boxes"], rows)
