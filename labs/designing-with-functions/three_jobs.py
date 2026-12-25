def ask_number(question, lowest):
    """Ask until the answer is a large enough whole number, and return it."""
    while True:
        answer = input(question)
        if answer.isdecimal() and int(answer) >= lowest:
            return int(answer)
        print(f"Please type a whole number, {lowest} or more.")


def share(price, tip, people):
    """Return each person's part of a bill with its tip in percent."""
    total = price + price * tip / 100
    return total / people


def main():
    """Ask about a bill and print each share."""
    price = ask_number("Price: ", 0)
    tip = ask_number("Tip in percent: ", 0)
    people = ask_number("People: ", 1)
    print(f"Each pays {share(price, tip, people):.2f}")


assert share(100, 0, 4) == 25
assert share(100, 20, 4) == 30
main()
