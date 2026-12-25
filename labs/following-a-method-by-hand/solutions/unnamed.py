"""Traces the method whose purpose is to be found."""

from tables import show

a = 17
b = 0
rows = [["the start", a, b]]
number = 0
while a >= 5:
    a = a - 5
    b = b + 1
    number = number + 1
    rows.append([f"round {number}", a, b])
show(["After", "A", "B"], rows)
