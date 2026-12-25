def ask_whole_number(question):
    pass


def money(cents):
    pass


def receipt_line(name, count, price):
    pass


def print_receipt(lines, total):
    pass


def main():
    """Ask for each thing bought, then print the receipt."""
    lines = ""
    total = 0
    # Ask for a name, a price and a count until the name is empty.
    # Add each line to lines, and its price to total.
    print_receipt(lines, total)
    print("The plan runs to its end.")


main()
