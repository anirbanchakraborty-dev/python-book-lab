"""Chooses change in a machine that holds only a few coins of each kind."""


def choose_coins(change, stock):
    """Return the coins set aside and the amount that is still missing."""
    aside = []
    missing = change
    for coin in [100, 50, 20, 10]:
        while coin <= missing and aside.count(coin) < stock[coin]:
            aside.append(coin)
            missing = missing - coin
    return aside, missing


for change, stock in [
    (70, {100: 0, 50: 1, 20: 1, 10: 0}),
    (70, {100: 0, 50: 0, 20: 3, 10: 1}),
    (60, {100: 0, 50: 1, 20: 3, 10: 0}),
]:
    held = ", ".join(f"{count} of {coin}" for coin, count in stock.items() if count)
    aside, missing = choose_coins(change, stock)
    chosen = ", ".join(str(coin) for coin in aside)
    result = "hand them out" if missing == 0 else "hand none out"
    print(f"change {change} from {held}: set aside {chosen}, missing {missing}, {result}")
