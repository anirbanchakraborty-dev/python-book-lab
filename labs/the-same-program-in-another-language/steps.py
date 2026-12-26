"""Prints each decision of both methods."""

cards = [5, 8, 2, 9, 4]
largest = cards[0]
print(f"first card {largest}")
for card in cards[1:]:
    if card > largest:
        print(f"card {card} is more than {largest}, so it is the largest")
        largest = card
    else:
        print(f"card {card} is not more than {largest}")

prices = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
wanted = 23
low = 0
high = len(prices) - 1
while low <= high:
    middle = (low + high) // 2
    print(f"low {low}, high {high}, middle {middle}, price {prices[middle]}")
    if prices[middle] == wanted:
        break
    if prices[middle] < wanted:
        low = middle + 1
    else:
        high = middle - 1
