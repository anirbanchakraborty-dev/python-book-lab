"""Traces an exchange that loses one of its two numbers."""

from tables import show

left = 3
right = 7
rows = [["Start.", left, right]]
left = right
rows.append(["Write the number in right into left.", left, right])
right = left
rows.append(["Write the number in left into right.", left, right])
show(["Step", "Left", "Right"], rows)
