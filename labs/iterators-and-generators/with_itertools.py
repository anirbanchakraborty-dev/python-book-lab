"""Uses six tools of itertools, each of which gives its values one at a time."""

from itertools import batched, chain, count, islice, pairwise, takewhile

print("count, without an end, cut short by islice")
print(" ", list(islice(count(10, 5), 4)))

print("chain, one list after another")
print(" ", list(chain(["Mon", "Tue"], ["Sat", "Sun"])))

print("takewhile, up to the first that fails")
print(" ", list(takewhile(lambda minutes: minutes < 30, [5, 12, 40, 8])))

print("pairwise, each value with the next")
readings = [18, 21, 20, 25]
print(" ", list(pairwise(readings)))
print("  changes:", [after - before for before, after in pairwise(readings)])

print("batched, in groups")
print(" ", list(batched("ABCDEFG", 3)))
