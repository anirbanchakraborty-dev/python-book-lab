"""Halves a list that is not sorted, which gives no error."""

from bisect import bisect_left

from halving import find

prices = [38, 5, 91, 12, 23, 2, 72, 16, 56, 8]
print("23 in the list:", 23 in prices)
print("found by halving at:", find(prices, 23))
print("12 in the list:", 12 in prices)
print("found by halving at:", find(prices, 12))
print("bisect would put 12 at:", bisect_left(prices, 12))
missed = [price for price in prices if find(prices, price) is None]
print(f"missed: {len(missed)} of {len(prices)}: {missed}")

in_order = sorted(prices)
missed = [price for price in in_order if find(in_order, price) is None]
print(f"missed after sorting: {len(missed)}")
