"""Gives every key the same hash. The answers stay right, the work grows."""

from hash_table import HashTable


def always_one(key):
    """A hash that is allowed, and useless."""
    return 1


print(f"{'keys':>5} {'own hash':>9} {'one hash':>9}")
for size in [10, 100, 1000]:
    looks = []
    for make_hash in [hash, always_one]:
        table = HashTable(size * 2, make_hash)
        for number in range(size):
            table.put(number, number * number)
        table.looks = 0
        for number in range(size):
            assert table.get(number) == number * number
        looks.append(table.looks)
    print(f"{size:>5,} {looks[0]:>9,} {looks[1]:>9,}")
