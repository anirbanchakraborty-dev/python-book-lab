"""Runs the machine on the examples, and tries every amount of change."""

from machine import give_change, take_coins
from tables import show

rows = []
for customer in [
    [100, 20, 10],
    [100, 100],
    [50, 50, 50],
    [100, 5, 50],
    [100, "cancel"],
    ["cancel"],
]:
    taken, paid, cancelled = take_coins(130, customer)
    back = taken if cancelled else give_change(paid - 130)
    drink = "no" if cancelled else "yes"
    shown = ", ".join(str(coin) for coin in customer)
    rows.append([shown, drink, ", ".join(str(coin) for coin in back) or "nothing"])
show(["Customer does", "Drink", "Coins handed back"], rows)

print()
for change in range(0, 100, 10):
    given = give_change(change)
    assert sum(given) == change
    print("change", change, "takes", len(given), "coins:", given)
