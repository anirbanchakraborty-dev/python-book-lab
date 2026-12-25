"""Two additions of Python 3.14: Placeholder, and strict in map."""

from functools import Placeholder, partial

without_spaces = partial(str.replace, Placeholder, " ", "")
print(without_spaces("two free seats"))

try:
    print(list(map(max, [3, 9, 4], [5, 2], strict=True)))
except ValueError as error:
    print("ValueError:", error)
print("without strict:", list(map(max, [3, 9, 4], [5, 2])))
