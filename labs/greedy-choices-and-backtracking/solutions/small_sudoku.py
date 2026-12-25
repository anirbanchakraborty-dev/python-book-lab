"""Solves a Sudoku of four rows, where 0 stands for an empty square."""

PUZZLE = [
    [0, 0, 0, 4],
    [0, 4, 0, 0],
    [0, 0, 1, 0],
    [3, 0, 0, 0],
]


def allowed(grid, row, column, number):
    """Say whether the number is missing from the row, column and block."""
    if number in grid[row] or number in [line[column] for line in grid]:
        return False
    top, left = row // 2 * 2, column // 2 * 2
    block = [grid[r][c] for r in (top, top + 1) for c in (left, left + 1)]
    return number not in block


def solve(grid, counts):
    """Fill the empty squares, and return whether it was possible."""
    for row in range(4):
        for column in range(4):
            if grid[row][column] != 0:
                continue
            for number in range(1, 5):
                if allowed(grid, row, column, number):
                    grid[row][column] = number
                    counts["written"] += 1
                    if solve(grid, counts):
                        return True
                    grid[row][column] = 0
                    counts["taken back"] += 1
            return False
    return True


if __name__ == "__main__":
    grid = [line.copy() for line in PUZZLE]
    counts = {"written": 0, "taken back": 0}
    print(solve(grid, counts))
    for line in grid:
        print(*line)
    print(counts)
    print(solve([[1, 2, 3, 0], [0, 0, 0, 4], [0] * 4, [0] * 4], counts))
