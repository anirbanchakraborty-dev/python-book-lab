"""Reads the list behind a heap as if it were sorted."""

import heapq

prices = [12, 7, 3, 9, 15, 5]
heapq.heapify(prices)
print("the list:             ", prices)
print("cheapest:             ", prices[0], min(prices))
print("three cheapest, wrong:", prices[:3])
print("most expensive, wrong:", prices[-1])

print("three cheapest:       ", heapq.nsmallest(3, prices))
print("most expensive:       ", max(prices))
print("in order:             ", [heapq.heappop(prices) for turn in range(6)])
