def fahrenheit(celsius):
    """Return a Celsius temperature in degrees Fahrenheit."""
    return celsius * 9 / 5 + 32


for degrees in range(0, 41, 10):
    print(f"{degrees:3} C is {fahrenheit(degrees):5.1f} F")
