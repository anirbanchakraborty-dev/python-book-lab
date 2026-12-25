answer = input("Guests: ")
try:
    guests = int(answer)
    print(f"Flour: {250 * gusts / 4:.0f} g")
except ValueError:
    print("Please type a whole number.")
