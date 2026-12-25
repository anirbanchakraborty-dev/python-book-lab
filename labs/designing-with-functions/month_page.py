def ask_number(question, lowest, highest):
    """Ask until the answer is a whole number in the range, and return it."""
    while True:
        answer = input(question)
        if answer.isdecimal() and lowest <= int(answer) <= highest:
            return int(answer)
        print(f"Please type a whole number from {lowest} to {highest}.")


def column_of(day, first_weekday):
    """Return the column of a day, from 1 for Monday to 7 for Sunday."""
    return (day + first_weekday - 2) % 7 + 1


def print_heading(month):
    """Print the month above the names of the weekdays."""
    print(f"{month:^21}")
    print(" Mo Tu We Th Fr Sa Su")


def print_days(length, first_weekday):
    """Print the days of the month, a week to a line."""
    print("   " * (first_weekday - 1), end="")
    for day in range(1, length + 1):
        print(f"{day:3}", end="")
        if column_of(day, first_weekday) == 7 or day == length:
            print()


def main():
    """Ask about a month and print its page."""
    month = input("Month: ")
    length = ask_number("Number of days: ", 28, 31)
    first_weekday = ask_number("First weekday, 1 for Monday: ", 1, 7)
    print()
    print_heading(month)
    print_days(length, first_weekday)


main()
