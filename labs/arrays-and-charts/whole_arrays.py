"""Does arithmetic on every item at once."""

import numpy as np

prices = np.array([30, 15, 40, 25])
sold = np.array([12, 20, 5, 8])

print("prices:       ", prices)
print("prices + 5:   ", prices + 5)
print("prices * 2:   ", prices * 2)
print("prices * sold:", prices * sold)
print("in total:     ", (prices * sold).sum())
print("smallest, largest, mean:", prices.min(), prices.max(), prices.mean())
print("where the largest is:", prices.argmax())

print("a list * 2:   ", [30, 15, 40, 25] * 2)

try:
    prices + np.array([1, 2, 3])
except ValueError as error:
    print("ValueError:", error)
