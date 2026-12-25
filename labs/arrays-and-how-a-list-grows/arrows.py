"""Shows that a list keeps arrows and not the objects themselves."""

import sys

short = "tea"
long = "tea " * 1000
print("texts:", sys.getsizeof(short), "and", sys.getsizeof(long), "bytes")
print("lists:", sys.getsizeof([short]), "and", sys.getsizeof([long]), "bytes")

empty = sys.getsizeof([])
for count in range(4):
    size = sys.getsizeof([None] * count)
    print(count, "arrows:", size, "bytes,", size - empty, "more than an empty list")

mixed = [21, "tea", [1, 2]]
twice = [mixed[2], mixed[2]]
twice[0].append(3)
print(mixed, twice, twice[0] is twice[1])
