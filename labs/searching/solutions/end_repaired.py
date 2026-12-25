"""Moves each end past the middle, so every round leaves fewer numbers."""

prices = [2, 5, 8, 12]
for wanted in [12, 13]:
    low = 0
    high = len(prices) - 1
    found = None
    while low <= high and found is None:
        before = high - low + 1
        middle = (low + high) // 2
        if prices[middle] == wanted:
            found = middle
        elif prices[middle] < wanted:
            low = middle + 1
        else:
            high = middle - 1
        left = 0 if found is not None else high - low + 1
        assert left < before
        print(f"wanted {wanted}: {before} possible before, {left} after")
    print("position:", found)
