"""Builds the logarithm to base 2 from repeated halving."""

import math


def halvings(number):
    """Count how often a number is halved, remainders dropped, before it is 1."""
    count = 0
    while number > 1:
        number = number // 2
        count = count + 1
    return count


number = 16
line = str(number)
while number > 1:
    number = number // 2
    line = line + " -> " + str(number)
print(line)
print("Halvings:", halvings(16), "and 2 to the power 4 is", 2**4)

print()
for number in [1, 2, 4, 8, 16, 1024, 1048576]:
    print(f"{number:>9,} {halvings(number):>3} {math.log2(number):>5}")

print()
print("Numbers in between")
for number in [10, 100, 1000]:
    print(f"{number:>9,} {halvings(number):>3} {math.log2(number):>5.2f}")
