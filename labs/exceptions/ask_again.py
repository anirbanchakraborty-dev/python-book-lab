def ask_number(prompt):
    """Ask until the answer is a whole number, and return it."""
    while True:
        answer = input(prompt)
        try:
            return int(answer)
        except ValueError:
            print("Please type a whole number, such as 4.")


guests = ask_number("Guests: ")
print(f"Flour: {250 * guests / 4:.0f} g")
