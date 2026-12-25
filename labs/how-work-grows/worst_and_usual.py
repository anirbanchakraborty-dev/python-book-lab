"""Compares the best, the worst and the usual search from the start."""


def looks(names, wanted):
    """Return how many names are read before the search stops."""
    count = 0
    for name in names:
        count = count + 1
        if name == wanted:
            break
    return count


queue = ["Anna", "Omar", "Leo", "Maya", "Ivan"]
for name in [*queue, "Rosa"]:
    print(f"{name:4} {looks(queue, name)}")

print()
for size in [5, 10, 100, 1000]:
    numbers = list(range(size))
    counts = [looks(numbers, wanted) for wanted in numbers]
    usual = sum(counts) / len(counts)
    print(f"{size:>4} items: best {min(counts)}, worst {max(counts)}, usual {usual}")
