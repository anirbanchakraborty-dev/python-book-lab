"""Adds up the coins in a jar and counts the ones of 50 or more."""

jar = [20, 50, 10, 100, 50]
total = 0
large = 0
for coin in jar:
    total = total + coin
    if coin >= 50:
        large = large + 1
print("total", total, "large coins", large)
