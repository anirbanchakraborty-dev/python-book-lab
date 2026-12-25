"""The vending machine as designed on paper, with the same names."""

COINS = [100, 50, 20, 10]


def take_coins(price, customer):
    """Take coins until the price is reached, or the customer gives up."""
    paid = 0
    taken = []
    for coin in customer:
        if coin == "cancel":
            return taken, paid, True
        if coin in COINS:
            paid = paid + coin
            taken.append(coin)
        if paid >= price:
            return taken, paid, False
    return taken, paid, True


def give_change(change):
    """Hand out coins, always the largest that is not too much."""
    given = []
    while change > 0:
        coin = next(coin for coin in COINS if coin <= change)
        given.append(coin)
        change = change - coin
    return given
