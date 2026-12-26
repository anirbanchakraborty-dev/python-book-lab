"""Keeps a table in one array, with cafe drinks as rows and days as columns."""

import numpy as np

drinks = ["tea", "coffee", "milk"]
sold = np.array([[12, 9, 15, 20], [7, 11, 8, 14], [3, 2, 4, 6]])

print(sold)
print("rows and columns:", sold.shape)
print("coffee on day 2:", sold[1, 2])
print("the row for coffee:", sold[1])
print("the column for day 2:", sold[:, 2])
print("for each day:", sold.sum(axis=0))
for name, total in zip(drinks, sold.sum(axis=1), strict=True):
    print(f"{name:7}{total:3}")
print("in one line of memory:", sold.ravel())
