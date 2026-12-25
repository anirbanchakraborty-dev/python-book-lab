answer = input("Guests: ")
try:
    guests = int(answer)
except ValueError:
    print("Please type a whole number.")
else:
    print(f"Flour: {250 * guests / 4:.0f} g")
