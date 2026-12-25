class Square:
    """A square on a board, given by its column and row."""

    def __init__(self, column, row):
        self.column = column
        self.row = row

    def __repr__(self):
        return f"Square({self.column}, {self.row})"

    def __eq__(self, other):
        if not isinstance(other, Square):
            return NotImplemented
        return (self.column, self.row) == (other.column, other.row)

    def __hash__(self):
        return hash((self.column, self.row))


STEPS = {"N": (0, 1), "S": (0, -1), "E": (1, 0), "W": (-1, 0)}

here = Square(0, 0)
visited = {here}
for letter in "NNESWN":
    across, up = STEPS[letter]
    here = Square(here.column + across, here.row + up)
    visited.add(here)

print("The walk ends at", here)
print("Different squares:", len(visited))
print(Square(1, 1) in visited, Square(5, 5) in visited)
