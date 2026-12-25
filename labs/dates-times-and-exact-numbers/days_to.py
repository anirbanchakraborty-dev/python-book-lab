from datetime import date


def days_to(today, event):
    """Return the number of days from one date to another."""
    return (event - today).days


print(days_to(date(2027, 3, 1), date(2027, 6, 19)))
print(days_to(date(2027, 12, 31), date(2028, 1, 1)))
print(days_to(date(2027, 6, 19), date(2027, 3, 1)))
