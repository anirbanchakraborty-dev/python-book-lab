"""Traces one sale at a price of 130, paid with two coins of 100."""

from machine import COINS
from tables import show

price = 130
paid = 0
change = "–"
rows = [["Write down 0 as paid.", "–", paid, change]]
for coin in [100, 100]:
    paid = paid + coin
    rows.append(["Take the coin and add it to paid.", coin, paid, change])
rows.append(["Drop the drink.", "–", paid, change])
change = paid - price
rows.append(["Write down paid minus the price as the change.", "–", paid, change])
while change > 0:
    coin = next(coin for coin in COINS if coin <= change)
    change = change - coin
    rows.append(["Hand it out and subtract it from the change.", coin, paid, change])
show(["Step", "Coin", "Paid", "Change"], rows)
