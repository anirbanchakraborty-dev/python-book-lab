"""Finds the shortest way through a maze, without storing its links."""

from collections import deque

MAZE = [
    "#########",
    "#S..#...#",
    "#.#.#.#.#",
    "#.#...#.#",
    "#.#####.#",
    "#......E#",
    "#########",
]


def find(maze, letter):
    """Return the row and the column of a letter."""
    for row, line in enumerate(maze):
        if letter in line:
            return row, line.index(letter)
    raise ValueError(f"there is no {letter} in the maze")


def neighbors(maze, square):
    """Return the open squares above, below, left and right of a square."""
    row, column = square
    around = [
        (row - 1, column),
        (row + 1, column),
        (row, column - 1),
        (row, column + 1),
    ]
    return [(r, c) for r, c in around if maze[r][c] != "#"]


def way(maze):
    """Return the squares from S to E, or an empty list."""
    start, end = find(maze, "S"), find(maze, "E")
    came_from = {start: None}
    waiting = deque([start])
    while waiting:
        square = waiting.popleft()
        if square == end:
            path = []
            while square is not None:
                path.append(square)
                square = came_from[square]
            return path[::-1]
        for neighbor in neighbors(maze, square):
            if neighbor not in came_from:
                came_from[neighbor] = square
                waiting.append(neighbor)
    return []


path = way(MAZE)
drawing = [list(line) for line in MAZE]
for row, column in path[1:-1]:
    drawing[row][column] = "o"
for line in drawing:
    print("".join(line))
print(len(path) - 1, "steps")

blocked = MAZE[:5] + ["#.#....E#"] + MAZE[6:]
print(len(way(blocked)) - 1, "steps with one more wall")
