def seconds(hours, minutes):
    """Return a length of time in seconds."""
    return hours * 3600 + minutes * 60


print(seconds(2, 30))
print(seconds(30, 2))
print(seconds(hours=2, minutes=30))
print(seconds(minutes=30, hours=2))
