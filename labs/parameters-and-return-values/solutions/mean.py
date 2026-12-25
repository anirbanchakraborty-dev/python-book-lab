def mean(first, second):
    """Return the number halfway between two numbers."""
    return (first + second) / 2


morning = mean(12, 15)
evening = mean(18, 11)
print("Morning:", morning)
print("Evening:", evening)
print("Day:", mean(morning, evening))
