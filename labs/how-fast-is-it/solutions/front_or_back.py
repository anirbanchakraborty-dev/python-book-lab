"""Predicts, then measures: adding at the front of a list or at its end."""

import timeit


def at_the_end(count):
    line = []
    for number in range(count):
        line.append(number)
    return line


def at_the_front(count):
    line = []
    for number in range(count):
        line.insert(0, number)
    return line


print("prediction for twice the items: the end x 2, the front x 4")
print("  items    end, ms   front, ms")
for count in [10_000, 20_000, 40_000]:
    row = f"{count:7,}"
    for function in [at_the_end, at_the_front]:
        times = timeit.repeat(lambda: function(count), number=1, repeat=3)
        row += f" {min(times) * 1000:10.2f}"
    print(row)
