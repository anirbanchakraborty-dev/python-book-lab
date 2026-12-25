"""Counts the ways to pay an amount, whatever the order of the coins."""


def ways_to_pay(amount, coins):
    """Let in one kind of coin after another, and show the table each time."""
    ways = [1] + [0] * amount
    for coin in coins:
        for part in range(coin, amount + 1):
            ways[part] += ways[part - coin]
        print(f"with {coin}: {ways}")
    return ways[amount]


print("ways to pay 6:", ways_to_pay(6, [1, 3, 4]))
