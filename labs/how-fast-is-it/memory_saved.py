"""Compares the memory of a list and of a generator that give the same sum."""

import tracemalloc


def peak(work):
    """Return the most memory in use while the work runs, in bytes."""
    tracemalloc.start()
    work()
    _, most = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return most


def sum_of_list(count):
    return sum([number * number for number in range(count)])


def sum_of_generator(count):
    return sum(number * number for number in range(count))


print("   numbers   list, bytes   generator, bytes")
for count in [1000, 10_000, 100_000]:
    in_list = peak(lambda: sum_of_list(count))
    one_by_one = peak(lambda: sum_of_generator(count))
    print(f"{count:10,} {in_list:13,} {one_by_one:18,}")
print("the same answer:", sum_of_list(1000) == sum_of_generator(1000))
