def change(cents: int) -> list[int]:
    """Return the coins that make up an amount, the largest first."""
    coins = []
    for coin in [50, 20, 10, 5, 1]:
        while cents >= coin:
            coins.append(coin)
            cents -= coin
    return coins


if __name__ == "__main__":
    print(change(88))
    print(change(70))
