def find_seat(free: dict[str, int], row: str) -> int | None:
    """Return a free seat of a row, or None if the row is full."""
    if row in free:
        return free[row]


seats = {"A": 14, "C": 3}
for row in ["A", "B"]:
    seat = find_seat(seats, row)
    print(f"Row {row}, seat {seat}, next to seat {seat + 1}")
