"""Finds the best value for a bag, with a table of things and weights."""

THINGS = [("lamp", 5, 10), ("book", 3, 6), ("food", 3, 6), ("map", 1, 1)]


def best_values(things, limit):
    """Return one row for each number of things, one box for each limit."""
    table = [[0] * (limit + 1)]
    for _, weight, value in things:
        before = table[-1]
        row = []
        for space in range(limit + 1):
            best = before[space]
            if weight <= space:
                best = max(best, before[space - weight] + value)
            row.append(best)
        table.append(row)
    return table


def packed(things, limit):
    """Walk back through the table and return the names of the things."""
    table = best_values(things, limit)
    names = []
    space = limit
    for number in range(len(things), 0, -1):
        if table[number][space] != table[number - 1][space]:
            name, weight, _ = things[number - 1]
            names.append(name)
            space -= weight
    return names[::-1]


if __name__ == "__main__":
    table = best_values(THINGS, 6)
    print(f"{'limit':<8}" + " ".join(f"{space:>2}" for space in range(7)))
    for name, row in zip(["nothing", *(f"+ {thing[0]}" for thing in THINGS)], table):
        print(f"{name:<8}" + " ".join(f"{value:>2}" for value in row))
    print("best value:", table[-1][-1], "with", ", ".join(packed(THINGS, 6)))
