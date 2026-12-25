def print_menu():
    """Print what the unit converter can do."""
    print("1  Distance, km to miles")
    print("2  Weight, kg to pounds")
    print("3  Temperature, Celsius to Fahrenheit")


print_menu()
choice = input("Choice: ").strip()
while choice != "1" and choice != "2" and choice != "3":
    print("Please choose 1, 2 or 3.")
    print_menu()
    choice = input("Choice: ").strip()

print("You chose", choice)
