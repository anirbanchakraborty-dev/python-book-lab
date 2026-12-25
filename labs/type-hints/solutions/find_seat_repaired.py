def find_seat(free: dict[str, int], row: str) -> int | None:
    """Return a free seat of a row, or None if the row is full."""
    if row in free:
        return free[row]
    return None


seats = {"A": 14, "C": 3}
for row in ["A", "B"]:
    seat = find_seat(seats, row)
    if seat is None:
        print(f"Row {row} is full.")
    else:
        print(f"Row {row}, seat {seat}, next to seat {seat + 1}")
