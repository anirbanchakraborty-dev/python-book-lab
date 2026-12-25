"""Finds the fewest coins for an amount by filling a table from 0 up."""


def coin_table(amount, coins):
    """Return the fewest coins and the last coin for each amount up to this one.

    An amount that the coins cannot make has None in both lists.
    """
    fewest = [0] + [None] * amount
    last = [None] * (amount + 1)
    for part in range(1, amount + 1):
        for coin in coins:
            if coin > part or fewest[part - coin] is None:
                continue
            count = fewest[part - coin] + 1
            if fewest[part] is None or count < fewest[part]:
                fewest[part] = count
                last[part] = coin
    return fewest, last


def change(amount, coins):
    """Return the coins by walking back through the table, or None."""
    fewest, last = coin_table(amount, coins)
    if fewest[amount] is None:
        return None
    given = []
    while amount > 0:
        given.append(last[amount])
        amount -= last[amount]
    return given


if __name__ == "__main__":
    for amount, coins in [(6, [1, 3, 4]), (68, [1, 2, 5, 10, 20, 50]), (6, [4, 5])]:
        print(f"{amount} from coins of {coins}: {change(amount, coins)}")
