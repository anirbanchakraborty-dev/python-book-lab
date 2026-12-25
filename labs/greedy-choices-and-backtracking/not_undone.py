"""Forgets to take a queen back before the next try."""


def safe(columns, column):
    """Say whether a queen in the next row is attacked by none so far."""
    row = len(columns)
    for other_row, other in enumerate(columns):
        if other == column or abs(other - column) == row - other_row:
            return False
    return True


def place(columns, size, undo):
    """Fill the rows that are left, and return whether it was possible."""
    if len(columns) == size:
        return True
    for column in range(size):
        if safe(columns, column):
            columns.append(column)
            if place(columns, size, undo):
                return True
            if undo:
                columns.pop()
    return False


for undo in [False, True]:
    columns = []
    print("undone:" if undo else "not undone:")
    print("  found:", place(columns, 4, undo))
    print("  queens on the board afterwards:", columns)
