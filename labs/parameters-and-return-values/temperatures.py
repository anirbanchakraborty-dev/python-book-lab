def fahrenheit(celsius):
    """Return a Celsius temperature in degrees Fahrenheit."""
    return celsius * 9 / 5 + 32


print(fahrenheit(0))
print(fahrenheit(100))
print(fahrenheit(-40))
print(fahrenheit(20) - fahrenheit(10))
