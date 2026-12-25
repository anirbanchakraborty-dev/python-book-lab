"""Moves an end to the middle, not past it, so the search has no end."""

prices = [2, 5, 8, 12]
wanted = 12
low = 0
high = len(prices) - 1
rounds = 0
while low <= high:
    middle = (low + high) // 2
    rounds += 1
    print(f"round {rounds}: low {low}, high {high}, middle {middle}")
    if prices[middle] == wanted:
        print("found")
        break
    if prices[middle] < wanted:
        low = middle
    else:
        high = middle
    if rounds == 6:
        print("stopped by hand")
        break
