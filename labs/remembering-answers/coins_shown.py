"""Shows how each box of the coin table is filled, for coins of 1, 3 and 4."""

from coins import change
from tables import show

COINS = [1, 3, 4]
fewest = [0]
last = [None]
rows = [[0, "", 0, ""]]
for amount in range(1, 11):
    tries = [(fewest[amount - coin] + 1, coin) for coin in COINS if coin <= amount]
    count, coin = min(tries)
    fewest.append(count)
    last.append(coin)
    shown = ", ".join(
        f"{coin} after {amount - coin}: {fewest[amount - coin] + 1}"
        for coin in COINS
        if coin <= amount
    )
    rows.append([amount, shown, count, coin])
show(["Amount", "Last coin, and coins in all", "Fewest", "Last coin"], rows)
print("6 is made of", change(6, COINS))
