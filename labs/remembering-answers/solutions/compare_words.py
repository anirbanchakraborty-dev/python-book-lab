"""Counts the changes of a letter that turn one word into another."""


def changes_table(first, second):
    """Return the changes between every start of one word and of the other."""
    table = [list(range(len(second) + 1))]
    for i, a in enumerate(first, 1):
        row = [i]
        for j, b in enumerate(second, 1):
            if a == b:
                row.append(table[i - 1][j - 1])
            else:
                row.append(1 + min(table[i - 1][j], row[j - 1], table[i - 1][j - 1]))
        table.append(row)
    return table


def changes(first, second):
    """Return the fewest letters to add, remove or replace."""
    return changes_table(first, second)[-1][-1]


if __name__ == "__main__":
    print("      " + "  ".join("stone"))
    for letter, row in zip(" store", changes_table("store", "stone")):
        print(letter, " ".join(f"{number:>2}" for number in row))
    for first, second in [
        ("store", "stone"),
        ("kitten", "sitting"),
        ("bread", "beard"),
        ("", "tea"),
        ("same", "same"),
    ]:
        print(f"{first!r} to {second!r}: {changes(first, second)}")
