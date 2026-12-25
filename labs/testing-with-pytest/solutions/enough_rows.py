def rows_needed(people: int, seats: int) -> int:
    """Return how many rows of seats hold all the people."""
    full_rows, left_over = divmod(people, seats)
    if left_over:
        return full_rows + 1
    return full_rows
