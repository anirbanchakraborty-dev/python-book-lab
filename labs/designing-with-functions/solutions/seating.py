LETTERS = "ABCDEF"


def ask_number(question, lowest, highest):
    """Ask until the answer is a whole number in the range, and return it."""
    while True:
        answer = input(question)
        if answer.isdecimal() and lowest <= int(answer) <= highest:
            return int(answer)
        print(f"Please type a whole number from {lowest} to {highest}.")


def seat_name(row, place):
    """Return the name of a seat, such as 3B for the second place in row 3."""
    return f"{row}{LETTERS[place - 1]}"


def is_taken(seat, taken):
    """Return whether a seat is in a text of names with spaces between them."""
    return f" {seat} " in f" {taken} "


def print_chart(rows, places, taken):
    """Print every row, with -- for a seat that is taken."""
    for row in range(1, rows + 1):
        for place in range(1, places + 1):
            seat = seat_name(row, place)
            print(f"{'--' if is_taken(seat, taken) else seat:>4}", end="")
        print()


def count_free(rows, places, taken):
    """Return the number of seats that are not taken."""
    free = 0
    for row in range(1, rows + 1):
        for place in range(1, places + 1):
            if not is_taken(seat_name(row, place), taken):
                free += 1
    return free


def main():
    """Ask about a room and print its seating chart."""
    rows = ask_number("Rows: ", 1, 20)
    places = ask_number("Seats in a row: ", 1, len(LETTERS))
    taken = input("Taken seats, such as 1A 2C: ").upper()
    print()
    print_chart(rows, places, taken)
    print("Free seats:", count_free(rows, places, taken))


assert seat_name(3, 2) == "3B"
assert is_taken("1A", "1A 2C")
assert not is_taken("1A", "11A 2C")
assert count_free(2, 3, "1A 2C") == 4
main()
