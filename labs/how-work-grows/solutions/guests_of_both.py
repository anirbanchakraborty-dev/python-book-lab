"""Finds the guests of two parties, first with a hidden loop, then without."""

from counted import Counted, start_again


def both_lists(first, second):
    """Search the second list again for every guest of the first."""
    return [guest for guest in first if guest in second]


def with_a_set(first, second):
    """Put the second list in a set once, and ask the set."""
    invited = set(second)
    return [guest for guest in first if guest in invited]


friday = ["Anna", "Omar", "Leo", "Maya"]
sunday = ["Leo", "Rosa", "Anna"]
print(both_lists(friday, sunday), with_a_set(friday, sunday))

for size in [10, 100, 1000]:
    first = [Counted(number) for number in range(size)]
    second = [Counted(number) for number in range(size, 2 * size)]
    start_again()
    both_lists(first, second)
    slow = Counted.compared
    start_again()
    with_a_set(first, second)
    print(f"{size:>5,} {slow:>10,} comparisons, or {Counted.hashed:>6,} hashes")
