"""Finds two prices that use up a voucher, with less time and more memory."""


def every_pair(prices, voucher):
    """Try each pair. Return the pair and the steps."""
    steps = 0
    for first in range(len(prices)):
        for second in range(first + 1, len(prices)):
            steps = steps + 1
            if prices[first] + prices[second] == voucher:
                return (prices[first], prices[second]), steps, 0
    return None, steps, 0


def remember(prices, voucher):
    """Ask for the missing part among the prices already seen."""
    seen = set()
    steps = 0
    for price in prices:
        steps = steps + 1
        if voucher - price in seen:
            return (voucher - price, price), steps, len(seen)
        seen.add(price)
    return None, steps, len(seen)


shop = [12, 7, 31, 18, 25, 9]
for way in [every_pair, remember]:
    print(way.__name__, way(shop, 43), way(shop, 100))

print()
for size in [10, 100, 1000]:
    even = [2 * number for number in range(size)]
    steps = [way(even, 1)[1] for way in [every_pair, remember]]
    print(f"{size:>5,} {steps[0]:>8,} steps, or {steps[1]:>5,} and as many places")
