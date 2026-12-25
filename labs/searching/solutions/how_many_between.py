"""Counts the values between two limits with two halving searches."""

from bisect import bisect_left, bisect_right


def how_many_between(numbers, lowest, highest):
    """Return how many numbers are neither below nor above the limits."""
    return bisect_right(numbers, highest) - bisect_left(numbers, lowest)


if __name__ == "__main__":
    ages = [3, 7, 7, 12, 18, 18, 25, 40, 64, 65]
    print("from 7 to 18:", how_many_between(ages, 7, 18))
    print("from 18 to 64:", how_many_between(ages, 18, 64))
    print("from 41 to 60:", how_many_between(ages, 41, 60))
