def size_name(liters):
    """Return the name of a bottle's size."""
    if liters < 0.5:
        return "small"
    if liters < 1.5:
        return "medium"
    return "large"
    print("this line never runs")


print(size_name(0.33))
print(size_name(1))
print(size_name(2))
