def ask_age() -> int:
    """Ask until the answer is a whole number."""
    while True:
        try:
            return int(input("Age: "))
        except ValueError:
            print("Please type a whole number.")


print("Next year:", ask_age() + 1)
