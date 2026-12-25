"""Removes every sold ticket in one pass, not with one pass for each."""


def one_at_a_time(tickets):
    """Close the gap after every ticket that is removed."""
    moved = 0
    place = 0
    while place < len(tickets):
        if tickets[place] == "sold":
            moved = moved + len(tickets) - place - 1
            tickets.pop(place)
        else:
            place = place + 1
    return moved


def in_one_pass(tickets):
    """Write each ticket that stays into the next free box."""
    free = 0
    moved = 0
    for ticket in tickets:
        if ticket != "sold":
            tickets[free] = ticket
            free = free + 1
            moved = moved + 1
    while len(tickets) > free:
        tickets.pop()
    return moved


row = ["A", "sold", "B", "sold", "sold", "C"]
for way in [one_at_a_time, in_one_pass]:
    copy = row.copy()
    moved = way(copy)
    print(way.__name__, copy, "moved", moved)

for count in [100, 1000]:
    row = ["sold", "free"] * (count // 2)
    print(count, one_at_a_time(row.copy()), in_one_pass(row.copy()))
