"""Checks what stays true while 5 is taken away from 17."""

from tables import show

a = 17
b = 0
rows = [["the start", a, b, b * 5 + a]]
number = 0
while a >= 5:
    a = a - 5
    b = b + 1
    number = number + 1
    rows.append([f"round {number}", a, b, b * 5 + a])
show(["After", "A", "B", "B times 5, plus A"], rows)
