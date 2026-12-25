"""Lists every order of some friends, and compares it with itertools."""

from itertools import permutations


def orders(waiting, line, found):
    """Put each waiting friend next in line, and take the friend back."""
    if not waiting:
        found.append(tuple(line))
        return
    for name in waiting:
        line.append(name)
        orders([other for other in waiting if other != name], line, found)
        line.pop()


friends = ["Anna", "Mei", "Omar"]
found = []
orders(friends, [], found)
for order in found:
    print(", ".join(order))
print("same as itertools:", found == list(permutations(friends)))
