"""Counts the items copied when an array grows by one box or doubles."""


def one_more(room):
    """Make the next array one box longer."""
    return room + 1


def double(room):
    """Make the next array twice as long."""
    return 2 * room


def copies(count, larger):
    """Return how many items are copied while a number of items is added."""
    room = 1
    copied = 0
    for used in range(count):
        if used == room:
            copied = copied + used
            room = larger(room)
    return copied


print("items    one more box       doubling  copies for one item")
for count in [10, 100, 1000, 10000]:
    doubled = copies(count, double)
    print(
        f"{count:>6,} {copies(count, one_more):>14,}"
        f" {doubled:>14,} {doubled / count:>8.2f}"
    )
