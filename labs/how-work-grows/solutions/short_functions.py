"""Counts the steps of five short functions as the size doubles."""


def ten_for_each(size):
    """Linear: the inner loop always has ten rounds."""
    steps = 0
    for item in range(size):
        for finger in range(10):
            steps = steps + 1
    return steps


def two_loops(size):
    """Linear: one loop after the other adds, it does not multiply."""
    steps = 0
    for item in range(size):
        steps = steps + 1
    for item in range(size):
        steps = steps + 1
    return steps


def triangle(size):
    """Quadratic: the inner loop grows with the outer one."""
    steps = 0
    for row in range(size):
        for column in range(row + 1):
            steps = steps + 1
    return steps


def thirds(size):
    """Logarithmic: dividing by 3 is a repeated division as well."""
    steps = 0
    while size > 1:
        size = size // 3
        steps = steps + 1
    return steps


def shrinking(size):
    """Linear: n + n/2 + n/4 and so on stays below 2 n."""
    steps = 0
    while size > 0:
        for item in range(size):
            steps = steps + 1
        size = size // 2
    return steps


for task in [ten_for_each, two_loops, triangle, thirds, shrinking]:
    counts = [task(size) for size in [100, 200, 400, 800]]
    print(f"{task.__name__:12}", *[f"{count:>8,}" for count in counts])
