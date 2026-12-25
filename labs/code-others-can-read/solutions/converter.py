"""Converts a distance, a weight or a temperature."""

KM_IN_A_MILE = 1.609344
KG_IN_A_POUND = 0.45359237


def km_to_miles(km: float) -> float:
    """Return a distance in miles."""
    return km / KM_IN_A_MILE


def kg_to_pounds(kg: float) -> float:
    """Return a weight in pounds."""
    return kg / KG_IN_A_POUND


def to_fahrenheit(celsius: float) -> float:
    """Return a temperature in degrees Fahrenheit.

    >>> to_fahrenheit(100)
    212.0
    """
    return celsius * 9 / 5 + 32


# Each choice has a question, a function and the names of the two units.
CONVERSIONS = {
    "1": ("Distance in km: ", km_to_miles, "km", "miles"),
    "2": ("Weight in kg: ", kg_to_pounds, "kg", "pounds"),
    "3": ("Temperature in degrees Celsius: ", to_fahrenheit, "C", "F"),
}


def main() -> None:
    """Ask for a conversion and an amount, and print the answer."""
    print("1  Distance, km to miles")
    print("2  Weight, kg to pounds")
    print("3  Temperature, Celsius to Fahrenheit")
    choice = input("Choice: ").strip()
    if choice not in CONVERSIONS:
        print("Please choose 1, 2 or 3.")
        return
    question, convert, unit, other_unit = CONVERSIONS[choice]
    amount = float(input(question))
    print(f"{amount:.1f} {unit} is {convert(amount):.1f} {other_unit}")


if __name__ == "__main__":
    main()
