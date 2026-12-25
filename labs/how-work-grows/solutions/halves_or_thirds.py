"""Compares dividing by 2 with dividing by 3, and shows why the base is left out."""

import math


def rounds(number, divisor):
    """Count the divisions that bring a number down to 1."""
    count = 0
    while number > 1:
        number = number // divisor
        count = count + 1
    return count


for number in [10, 1000, 1_000_000, 1_000_000_000]:
    ratio = math.log2(number) / math.log(number, 3)
    print(f"{number:>13,} {rounds(number, 2):>3} {rounds(number, 3):>3} {ratio:.3f}")
