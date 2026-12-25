"""Stores each answer under everything it depends on."""

from functools import cache

answers = {}


def fewest(amount, coins):
    """Return the fewest coins for an amount. Coins of 1 are always there."""
    if amount == 0:
        return 0
    key = (amount, coins)
    if key not in answers:
        counts = [fewest(amount - coin, coins) for coin in coins if coin <= amount]
        answers[key] = min(counts) + 1
    return answers[key]


@cache
def fewest_cached(amount, coins):
    """Do the same, with every argument in the key."""
    if amount == 0:
        return 0
    return 1 + min(
        fewest_cached(amount - coin, coins) for coin in coins if coin <= amount
    )


for coins in [(1, 3, 4), (1, 5), (1, 6), (1,)]:
    print(f"6 from coins of {coins}: {fewest(6, coins)}, {fewest_cached(6, coins)}")

try:
    fewest_cached(6, [1, 3, 4])
except TypeError as error:
    print("TypeError:", error)
