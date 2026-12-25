"""Fills a table and counts the boxes looked into for a key that is missing."""

import random

from hash_table import HashTable

SIZE = 1024
chance = random.Random(1)


def words(amount):
    """Return different words of eight letters, the same on every run."""
    found = {}
    while len(found) < amount:
        word = ""
        for place in range(8):
            word = word + "abcdefghijklmnopqrstuvwxyz"[int(chance.random() * 26)]
        found[word] = True
    return list(found)


keys = words(2 * SIZE)
stored = keys[:SIZE]
missing = keys[SIZE:]
table = HashTable(SIZE)

print(f"{'boxes in use':>12} {'found':>7} {'missing':>8}")
filled = 0
for eighths in range(1, 9):
    until = SIZE * eighths // 8
    if eighths == 8:
        until = SIZE - 1
    for key in stored[filled:until]:
        table.put(key, 0)
    filled = until

    table.looks = 0
    for key in stored[:filled]:
        table.get(key)
    found = table.looks / filled
    table.looks = 0
    for key in missing:
        assert key not in table
    average = table.looks / len(missing)
    print(f"{filled / SIZE:>12.1%} {found:>7.1f} {average:>8.1f}")
