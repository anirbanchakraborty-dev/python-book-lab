def moves(height):
    """Return the number of moves that a tower needs."""
    if height == 0:
        return 0
    return moves(height - 1) + 1 + moves(height - 1)


def moves_once(height):
    """Return the same number with one call in each step."""
    if height == 0:
        return 0
    return 2 * moves_once(height - 1) + 1


for height in range(1, 6):
    print(height, moves(height), moves_once(height))
print(64, moves_once(64))
