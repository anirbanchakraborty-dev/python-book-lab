"""Two versions that grow alike, although one is quicker."""

import timeit


def with_loop(numbers):
    total = 0
    for number in numbers:
        total += number
    return total


print("prediction for four times the numbers: both x 4")
print("numbers   loop, ms   sum(), ms")
for count in [50_000, 200_000, 800_000]:
    numbers = list(range(count))
    row = f"{count:7,}"
    for function in [with_loop, sum]:
        times = timeit.repeat(lambda: function(numbers), number=1, repeat=5)
        row += f" {min(times) * 1000:10.2f}"
    print(row)
