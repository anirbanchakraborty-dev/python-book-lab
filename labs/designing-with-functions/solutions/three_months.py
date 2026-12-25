def column_of(day, first_weekday):
    """Return the column of a day, from 1 for Monday to 7 for Sunday."""
    return (day + first_weekday - 2) % 7 + 1


def next_first_weekday(length, first_weekday):
    """Return the weekday on which the following month starts."""
    return column_of(length + 1, first_weekday)


def print_page(month, length, first_weekday):
    """Print the page of one month and an empty line."""
    print(f"{month:^21}")
    print(" Mo Tu We Th Fr Sa Su")
    print("   " * (first_weekday - 1), end="")
    for day in range(1, length + 1):
        print(f"{day:3}", end="")
        if column_of(day, first_weekday) == 7 or day == length:
            print()
    print()


def main():
    """Print the first three months of 2027, which starts on a Friday."""
    first_weekday = 5
    print_page("January 2027", 31, first_weekday)
    first_weekday = next_first_weekday(31, first_weekday)
    print_page("February 2027", 28, first_weekday)
    first_weekday = next_first_weekday(28, first_weekday)
    print_page("March 2027", 31, first_weekday)


assert next_first_weekday(31, 5) == 1
assert next_first_weekday(28, 1) == 1
assert next_first_weekday(30, 7) == 2
main()
