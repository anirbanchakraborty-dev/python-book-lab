"""Counts the ways from the top left to the bottom right of a grid.

Each step goes right or down. A # is a closed corner.
"""

STREETS = [
    ".....",
    "..#..",
    ".....",
    "#....",
]


def paths(grid):
    """Return a table with the number of ways to each corner."""
    ways = [[0] * len(line) for line in grid]
    for row, line in enumerate(grid):
        for column, corner in enumerate(line):
            if corner == "#":
                continue
            if row == 0 and column == 0:
                ways[row][column] = 1
                continue
            above = ways[row - 1][column] if row > 0 else 0
            left = ways[row][column - 1] if column > 0 else 0
            ways[row][column] = above + left
    return ways


if __name__ == "__main__":
    for grid in [["....."] * 4, STREETS]:
        ways = paths(grid)
        for line in ways:
            print(" ".join(f"{number:>3}" for number in line))
        print("ways to the last corner:", ways[-1][-1])
    print(f"in a grid of 20 by 20: {paths(['.' * 20] * 20)[-1][-1]:,}")
