"""Finds the fewest coins by trying every way to make an amount."""


def fewest_coins(amount, coins):
    """Return the shortest list of coins for the amount, or None."""
    if amount == 0:
        return []
    if not coins:
        return None
    first, *others = coins
    best = fewest_coins(amount, others)
    if first <= amount:
        rest = fewest_coins(amount - first, coins)
        if rest is not None and (best is None or len(rest) + 1 < len(best)):
            best = [first, *rest]
    return best


if __name__ == "__main__":
    print(fewest_coins(6, [1, 3, 4]))
    print(fewest_coins(6, [4, 5]))
