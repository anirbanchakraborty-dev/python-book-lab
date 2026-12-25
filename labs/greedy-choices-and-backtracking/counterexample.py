"""Looks for an amount at which the greedy way gives too many coins."""

from change import greedy_change
from every_change import fewest_coins
from tables import show


def text(coins):
    return " + ".join(str(coin) for coin in coins)


rows = []
for amount in range(1, 11):
    greedy = greedy_change(amount, [1, 3, 4])
    fewest = fewest_coins(amount, [1, 3, 4])
    verdict = "same" if len(greedy) == len(fewest) else "greedy gives too many"
    rows.append([amount, text(greedy), text(fewest), verdict])
show(["Amount", "Greedy", "Fewest", ""], rows)

print()
for coins in [[1, 3, 4], [1, 2, 5, 10, 20, 50], [1, 5, 10, 25]]:
    wrong = [
        amount
        for amount in range(1, 101)
        if len(greedy_change(amount, coins)) > len(fewest_coins(amount, coins))
    ]
    first = f", first at {wrong[0]}" if wrong else ""
    print(f"{coins}: wrong for {len(wrong)} of 100 amounts{first}")
