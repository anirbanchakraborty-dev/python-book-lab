"""Two ways to ask whether a value comes twice, with a count of the looks."""


def with_list(values):
    """Remember the values in a list, and search all of it each time."""
    seen = []
    for value in values:
        if value in seen:
            return True
        seen.append(value)
    return False


def with_set(values):
    """Remember the values in a set, which finds a value by its hash."""
    seen = set()
    for value in values:
        if value in seen:
            return True
        seen.add(value)
    return False


def looks_with_list(count):
    """Return the comparisons with_list makes when no value comes twice."""
    return count * (count - 1) // 2
