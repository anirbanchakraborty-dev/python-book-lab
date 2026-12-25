"""Finds a square root by halving the numbers that are still possible."""

import math


def whole_root(number):
    """Return the largest whole number whose square is not above the number."""
    low = 0
    high = number
    while low < high:
        middle = (low + high + 1) // 2
        if middle * middle <= number:
            low = middle
        else:
            high = middle - 1
    return low


def root(number, rounds):
    """Return two numbers with the square root of the number between them."""
    low, high = 0.0, max(1.0, number)
    for _ in range(rounds):
        middle = (low + high) / 2
        if middle * middle <= number:
            low = middle
        else:
            high = middle
    return low, high


if __name__ == "__main__":
    for number in [0, 1, 24, 25, 1000000]:
        print(
            f"whole root of {number}: {whole_root(number)}, math: {math.isqrt(number)}"
        )
    for rounds in [5, 10, 20, 30]:
        low, high = root(2, rounds)
        print(f"{rounds} rounds: from {low:.9f} to {high:.9f}")
    print(f"math.sqrt(2): {math.sqrt(2):.9f}")
