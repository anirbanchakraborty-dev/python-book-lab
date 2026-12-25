"""Turn temperatures from one scale into another."""

FREEZING = 32


def fahrenheit(celsius):
    """Return a Celsius temperature in degrees Fahrenheit."""
    return celsius * 9 / 5 + FREEZING


def celsius(fahrenheit):
    """Return a Fahrenheit temperature in degrees Celsius."""
    return (fahrenheit - FREEZING) * 5 / 9
