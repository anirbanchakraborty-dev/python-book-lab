"""Makes change greedily: always the largest coin that still fits."""


def greedy_change(amount, coins):
    """Return the coins, largest first, or None if some amount is left."""
    given = []
    for coin in sorted(coins, reverse=True):
        while coin <= amount:
            given.append(coin)
            amount -= coin
    return given if amount == 0 else None


if __name__ == "__main__":
    for amount, coins in [(68, [1, 2, 5, 10, 20, 50]), (6, [1, 3, 4]), (6, [4, 5])]:
        print(f"{amount} from coins of {coins}")
        left = amount
        given = greedy_change(amount, coins)
        for coin in given or []:
            left -= coin
            print(f"  take {coin}, {left} left")
        print(f"  {len(given)} coins" if given else "  no change found")
