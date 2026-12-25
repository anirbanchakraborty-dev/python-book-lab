"""Finds the ten largest of many numbers with a heap of ten."""

import heapq
import random

chance = random.Random(8)
numbers = [int(chance.random() * 1_000_000) for turn in range(100_000)]

best = []
replaced = 0
for number in numbers:
    if len(best) < 10:
        heapq.heappush(best, number)
    elif number > best[0]:  # larger than the smallest of the ten
        heapq.heapreplace(best, number)
        replaced = replaced + 1

print("numbers read:", f"{len(numbers):,}")
print("kept in memory:", len(best), "and replaced", replaced, "times")
print(sorted(best, reverse=True))
print("same as nlargest:", sorted(best, reverse=True) == heapq.nlargest(10, numbers))
print("same as sorting:", sorted(best) == sorted(numbers)[-10:])
