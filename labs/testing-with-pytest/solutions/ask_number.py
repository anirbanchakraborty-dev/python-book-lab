def ask_number(question: str) -> int:
    """Ask until the answer is a whole number, and return it."""
    while True:
        try:
            return int(input(question))
        except ValueError:
            print("Please type a whole number.")


if __name__ == "__main__":
    print(ask_number("How many guests? ") * 2, "slices of bread")
