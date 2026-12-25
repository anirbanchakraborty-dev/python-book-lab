def column_of(day, first_weekday):
    """Return the column of a day, from 1 for Monday to 7 for Sunday."""
    return (day + first_weekday - 1) % 7


assert column_of(1, 5) == 5
assert column_of(3, 5) == 7
print("Every check passed.")
