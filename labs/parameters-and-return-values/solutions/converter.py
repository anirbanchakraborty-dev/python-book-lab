KM_IN_A_MILE = 1.609344
KG_IN_A_POUND = 0.45359237


def miles(km):
    """Return a distance in miles."""
    return km / KM_IN_A_MILE


def pounds(kg):
    """Return a weight in pounds."""
    return kg / KG_IN_A_POUND


def fahrenheit(celsius):
    """Return a temperature in degrees Fahrenheit."""
    return celsius * 9 / 5 + 32


def result(value, unit, new_value, new_unit):
    """Return the line that reports one conversion."""
    return f"{value:.1f} {unit} is {new_value:.1f} {new_unit}"


print("1  Distance, km to miles")
print("2  Weight, kg to pounds")
print("3  Temperature, Celsius to Fahrenheit")
choice = input("Choice: ").strip()

if choice == "1":
    km = float(input("Distance in km: "))
    print(result(km, "km", miles(km), "miles"))
elif choice == "2":
    kg = float(input("Weight in kg: "))
    print(result(kg, "kg", pounds(kg), "pounds"))
elif choice == "3":
    celsius = float(input("Temperature in degrees Celsius: "))
    print(result(celsius, "C", fahrenheit(celsius), "F"))
else:
    print("Please choose 1, 2 or 3.")
