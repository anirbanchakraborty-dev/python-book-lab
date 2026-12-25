def without_repeats[T](items: list[T]) -> list[T]:
    """Return the items in the same order, each one only once."""
    kept: list[T] = []
    for item in items:
        if item not in kept:
            kept.append(item)
    return kept


print(without_repeats(["tea", "cake", "tea", "milk", "cake"]))
print(without_repeats([3, 1, 3, 3, 2]))
print(without_repeats([[1, 2], [1, 2]]))
