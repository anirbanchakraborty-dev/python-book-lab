def column_of(day, first_weekday):
    """Return the column of a day, from 1 for Monday to 7 for Sunday."""
    return (day + first_weekday - 2) % 7 + 1


# In a month that starts on a Friday, the 3rd is a Sunday.
assert column_of(1, 5) == 5
assert column_of(3, 5) == 7
assert column_of(4, 5) == 1
assert column_of(28, 1) == 7
print("Every check passed.")
