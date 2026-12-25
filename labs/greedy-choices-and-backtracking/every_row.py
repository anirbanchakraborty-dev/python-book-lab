"""Finds the same queens by trying every order of the columns with itertools."""

from itertools import combinations, permutations

print(list(permutations("ABC")))
print(list(combinations("ABC", 2)))

tried = 0
found = []
for columns in permutations(range(8)):
    tried += 1
    pairs = combinations(enumerate(columns), 2)
    if all(abs(a - b) != second - first for (first, a), (second, b) in pairs):
        found.append(columns)
print(f"{tried:,} orders tried, {len(found)} ways, the first is {found[0]}")
