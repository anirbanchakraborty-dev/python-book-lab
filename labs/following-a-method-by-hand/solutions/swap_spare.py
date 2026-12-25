"""Traces an exchange that uses a third box."""

from tables import show

left = 3
right = 7
rows = [["Start.", left, right, "–"]]
spare = left
rows.append(["Write the number in left into spare.", left, right, spare])
left = right
rows.append(["Write the number in right into left.", left, right, spare])
right = spare
rows.append(["Write the number in spare into right.", left, right, spare])
show(["Step", "Left", "Right", "Spare"], rows)
