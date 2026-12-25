"""Shows both ends in each round, and checks what stays true."""

from tables import show


def rounds(numbers, wanted):
    """Return one row for each round of the search."""
    low = 0
    high = len(numbers) - 1
    rows = []
    while low <= high:
        # Everything left of low is too small, everything right of high too large.
        assert all(number < wanted for number in numbers[:low])
        assert all(number > wanted for number in numbers[high + 1 :])
        middle = (low + high) // 2
        left = " ".join(str(number) for number in numbers[low : high + 1])
        row = [len(rows) + 1, low, high, middle, numbers[middle]]
        if numbers[middle] == wanted:
            rows.append([*row, "found", left])
            return rows
        if numbers[middle] < wanted:
            rows.append([*row, f"low becomes {middle + 1}", left])
            low = middle + 1
        else:
            rows.append([*row, f"high becomes {middle - 1}", left])
            high = middle - 1
    rows.append([len(rows) + 1, low, high, "", "", "low has passed high", ""])
    return rows


prices = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
for wanted in [23, 24]:
    print("wanted:", wanted)
    show(
        [
            "Round",
            "Low",
            "High",
            "Middle",
            "Number there",
            "What happens",
            "Possible before",
        ],
        rounds(prices, wanted),
    )
    print()
