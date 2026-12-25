"""Counts how often keys are compared in a list and in a dictionary."""


class Name:
    """A name that counts its comparisons and its hashes."""

    compared = 0
    hashed = 0

    def __init__(self, text):
        self.text = text

    def __eq__(self, other):
        Name.compared = Name.compared + 1
        return self.text == other.text

    def __hash__(self):
        Name.hashed = Name.hashed + 1
        return hash(self.text)


print(f"{'keys':>7} {'list':>8} {'dictionary':>11} {'hashes':>7}")
for size in [10, 100, 1000, 10_000]:
    in_list = []
    in_dictionary = {}
    for number in range(size):
        in_list.append(Name(f"guest {number}"))
        in_dictionary[Name(f"guest {number}")] = number
    wanted = Name(f"guest {size - 1}")  # equal to a stored name, not the same

    Name.compared = 0
    assert wanted in in_list
    by_list = Name.compared

    Name.compared = 0
    Name.hashed = 0
    assert in_dictionary[wanted] == size - 1
    print(f"{size:>7,} {by_list:>8,} {Name.compared:>11} {Name.hashed:>7}")
