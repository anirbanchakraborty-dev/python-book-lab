"""Traces the method that takes the smaller number away from the larger."""

import sys

from tables import show


def follow(a, b):
    rows = [["the start", a, b]]
    number = 0
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
        number = number + 1
        rows.append([f"round {number}", a, b])
    return rows


show(["After", "A", "B"], follow(int(sys.argv[1]), int(sys.argv[2])))
