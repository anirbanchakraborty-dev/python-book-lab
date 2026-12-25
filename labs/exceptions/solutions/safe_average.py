def average(numbers):
    """Return the average of a list, or None when the list is empty."""
    try:
        return sum(numbers) / len(numbers)
    except ZeroDivisionError:
        return None


print(average([12, 15, 18]))
print(average([]))
