def print_heading(month):
    """Print the month above the names of the weekdays."""
    print(f"{month:^21}")
    print(" Mo Tu We Th Fr Sa Su")


def print_days(length, first_weekday):
    pass


def main():
    """Print the page for January 2027, which starts on a Friday."""
    print_heading("January 2027")
    print_days(31, 5)


main()
