"""Tries the search at the edges, where it is most likely to be wrong."""

from halving import find
from tables import show

tests = [
    ("an empty list", [], 5, None),
    ("one number, wanted", [5], 5, 0),
    ("one number, smaller", [5], 7, None),
    ("one number, larger", [5], 3, None),
    ("two numbers, the first", [5, 9], 5, 0),
    ("two numbers, the last", [5, 9], 9, 1),
    ("before the first", [2, 5, 8], 1, None),
    ("after the last", [2, 5, 8], 9, None),
    ("between two", [2, 5, 8], 6, None),
]
rows = []
for name, numbers, wanted, right in tests:
    answer = find(numbers, wanted)
    rows.append(
        [name, numbers, wanted, answer, "right" if answer == right else "WRONG"]
    )
show(["Case", "List", "Wanted", "Answer", ""], rows)

checked = 0
for length in range(33):
    numbers = list(range(0, 2 * length, 2))
    for wanted in range(-1, 2 * length + 1):
        right = numbers.index(wanted) if wanted in numbers else None
        assert find(numbers, wanted) == right
        checked += 1
print(checked, "more searches, in lists of up to 32 numbers, are right")
