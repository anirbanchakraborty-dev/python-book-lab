def days_in(month: int, leap_year: bool) -> int:
    """Return the number of days in a month."""
    match month:
        case 2:
            return 29 if leap_year else 28
        case 4 | 6 | 9 | 11:
            return 30
        case 1 | 3 | 5 | 7 | 8 | 10 | 12:
            return 31
        case _:
            raise ValueError(f"there is no month {month}")


print(days_in(2, True))
print(days_in(9, False))
print(days_in(12, False))
try:
    print(days_in(13, False))
except ValueError as error:
    print("Refused:", error)
