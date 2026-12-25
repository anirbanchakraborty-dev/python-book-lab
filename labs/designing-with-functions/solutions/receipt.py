def ask_whole_number(question):
    """Ask until the answer is a whole number, and return it."""
    answer = input(question)
    while not answer.isdecimal():
        print("Please type a whole number.")
        answer = input(question)
    return int(answer)


def money(cents):
    """Return an amount of cents as dollars with two decimals."""
    return f"{cents // 100}.{cents % 100:02}"


def receipt_line(name, count, price):
    """Return the line for one thing, with its price in cents."""
    return f"{name:<14}{count:>3}{money(count * price):>9}"


def print_receipt(lines, total):
    """Print the finished receipt."""
    print()
    print(f"{'Corner Shop':^26}")
    print("-" * 26)
    print(lines, end="")
    print("-" * 26)
    print(f"{'Total':<14}{money(total):>12}")


def main():
    """Ask for each thing bought, then print the receipt."""
    lines = ""
    total = 0
    while name := input("Item, or Enter to finish: ").strip():
        price = ask_whole_number("Price in cents: ")
        count = ask_whole_number("How many: ")
        lines += receipt_line(name, count, price) + "\n"
        total += count * price
    print_receipt(lines, total)


assert money(5) == "0.05"
assert money(1230) == "12.30"
main()
