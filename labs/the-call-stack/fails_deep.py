def share(total, people):
    """Return what each person pays."""
    return total / people


def table_share(price, tip, people):
    """Return each person's part of a bill with its tip."""
    bill = price + tip
    return share(bill, people)


def print_share(name, people):
    """Print each person's part of the bill at one table."""
    each = table_share(54, 6, people)
    print(name, each)


print_share("Window table", 4)
print_share("Corner table", 0)
print("done")
