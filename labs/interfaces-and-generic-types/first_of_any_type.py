def first[T](items: list[T]) -> T:
    """Return the first item of a list."""
    return items[0]


name = first(["Anna", "Omar"])
print(name.upper())
number = first([7, 8, 9])
print(number + 1)
