"""Finds a number in a sorted list by halving."""


def find(numbers: list[int], wanted: int) -> int | None:
    """Return a position of the number, or None if it is not there."""
    low = 0
    high = len(numbers) - 1
    while low <= high:
        middle = (low + high) // 2
        if numbers[middle] == wanted:
            return middle
        if numbers[middle] < wanted:
            low = middle + 1
        else:
            high = middle - 1
    return None


if __name__ == "__main__":
    prices = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for wanted in [23, 2, 91, 24]:
        print(wanted, "is at position", find(prices, wanted))
