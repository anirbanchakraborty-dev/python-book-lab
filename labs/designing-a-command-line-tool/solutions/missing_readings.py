"""Counts the readings that should have come between two others."""


def missing(apart: int, every: int) -> int:
    """Return how many readings are missing between two that are apart minutes away."""
    return (apart - 1) // every


print("apart  every  missing")
for apart, every in [(60, 60), (61, 60), (90, 60), (120, 60), (240, 60), (5, 60), (30, 10)]:
    print(f"{apart:>5}{every:>7}{missing(apart, every):>9}")
