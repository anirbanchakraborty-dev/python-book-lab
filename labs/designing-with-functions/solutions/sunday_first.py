def column_of(day, first_weekday):
    """Return the column of a day, from 1 for Sunday to 7 for Saturday."""
    return (day + first_weekday - 1) % 7 + 1


def print_heading(month):
    """Print the month above the names of the weekdays."""
    print(f"{month:^21}")
    print(" Su Mo Tu We Th Fr Sa")


def print_days(length, first_weekday):
    """Print the days of the month, a week to a line."""
    print("   " * (column_of(1, first_weekday) - 1), end="")
    for day in range(1, length + 1):
        print(f"{day:3}", end="")
        if column_of(day, first_weekday) == 7 or day == length:
            print()


def main():
    """Print two months whose first weekdays are known."""
    print_heading("November 2026")
    print_days(30, 7)
    print()
    print_heading("January 2027")
    print_days(31, 5)


assert column_of(1, 7) == 1
assert column_of(1, 1) == 2
assert column_of(1, 6) == 7
main()
