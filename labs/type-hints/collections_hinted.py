def longest(names: list[str]) -> str:
    """Return the longest name."""
    return max(names, key=len)


def total(prices: dict[str, float]) -> float:
    """Add all prices."""
    return sum(prices.values())


def middle(
    point: tuple[float, float], other: tuple[float, float]
) -> tuple[float, float]:
    """Return the point halfway between two points."""
    return ((point[0] + other[0]) / 2, (point[1] + other[1]) / 2)


def average(marks: tuple[int, ...]) -> float:
    """Return the average of any number of marks."""
    return sum(marks) / len(marks)


seen: set[str] = set()
seen.add("Mei")
print(longest(["Mei", "Anna", "Leo"]))
print(total({"tea": 2.5, "cake": 4}))
print(middle((0, 0), (4, 10)))
print(average((7, 8, 9)))
print(seen)
