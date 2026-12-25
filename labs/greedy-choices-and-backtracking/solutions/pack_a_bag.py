"""Lists every way to pack a bag, then compares the best with a greedy one."""

THINGS = [("lamp", 5, 10), ("book", 3, 6), ("food", 3, 6), ("map", 1, 1)]
LIMIT = 6


def every_way(things, number, packed, found):
    """Leave out or pack each thing in turn, and collect the results."""
    if number == len(things):
        found.append(packed.copy())
        return
    every_way(things, number + 1, packed, found)
    packed.append(things[number])
    every_way(things, number + 1, packed, found)
    packed.pop()


def weight(packed):
    return sum(thing[1] for thing in packed)


def value(packed):
    return sum(thing[2] for thing in packed)


def names(packed):
    return ", ".join(thing[0] for thing in packed) or "nothing"


found = []
every_way(THINGS, 0, [], found)
for packed in found:
    verdict = f"value {value(packed)}" if weight(packed) <= LIMIT else "too heavy"
    print(f"{names(packed)}: {weight(packed)} kg, {verdict}")
print(len(found), "ways")
best = max((packed for packed in found if weight(packed) <= LIMIT), key=value)
print(f"best: {names(best)}, value {value(best)}")

greedy = []
for thing in sorted(THINGS, key=lambda thing: thing[2], reverse=True):
    if weight([*greedy, thing]) <= LIMIT:
        greedy.append(thing)
print(f"most valuable first: {names(greedy)}, value {value(greedy)}")
