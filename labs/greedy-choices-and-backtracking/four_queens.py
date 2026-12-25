"""Places four queens, and prints every try, every queen placed and every undo."""


def safe(columns, column):
    """Say whether a queen in the next row is attacked by none so far."""
    row = len(columns)
    for other_row, other in enumerate(columns):
        if other == column or abs(other - column) == row - other_row:
            return False
    return True


def place(columns, size):
    """Fill the rows that are left, and return whether it was possible."""
    row = len(columns)
    if row == size:
        return True
    for column in range(size):
        if not safe(columns, column):
            continue
        columns.append(column)
        print(f"{'  ' * row}row {row}: queen in column {column}  {columns}")
        if place(columns, size):
            return True
        columns.pop()
        print(f"{'  ' * row}row {row}: taken back  {columns}")
    return False


columns = []
print(place(columns, 4))
for column in columns:
    print(" ".join("Q" if square == column else "." for square in range(4)))
