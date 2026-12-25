"""Finds every way to place eight queens, and counts the squares tried."""


class Queens:
    """A board on which queens are placed row by row."""

    def __init__(self, size):
        self.size = size
        self.columns = []
        self.found = []
        self.tried = 0
        self.tried_for_first = 0

    def safe(self, column):
        """Say whether a queen in the next row is attacked by none so far."""
        self.tried += 1
        row = len(self.columns)
        for other_row, other in enumerate(self.columns):
            if other == column or abs(other - column) == row - other_row:
                return False
        return True

    def place(self):
        """Fill the rows that are left in every possible way."""
        if len(self.columns) == self.size:
            if not self.found:
                self.tried_for_first = self.tried
            self.found.append(self.columns.copy())
            return
        for column in range(self.size):
            if self.safe(column):
                self.columns.append(column)
                self.place()
                self.columns.pop()


if __name__ == "__main__":
    board = Queens(8)
    board.place()
    first = board.found[0]
    print("first way found:", first)
    for column in first:
        print(" ".join("Q" if square == column else "." for square in range(8)))
    print(f"squares tried for the first way: {board.tried_for_first:,}")
    print(f"ways: {len(board.found)}, squares tried in all: {board.tried:,}")
    print(f"ways to put one queen in each row: {8**8:,}")
    for size in range(1, 8):
        board = Queens(size)
        board.place()
        ways = len(board.found)
        print(f"{size} by {size}: ways {ways}, squares tried {board.tried:,}")
