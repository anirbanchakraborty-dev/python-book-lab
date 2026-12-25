def fibonacci(place):
    """Return the number at a place in 0, 1, 1, 2, 3, 5, 8 and so on."""
    current = 0
    following = 1
    for step in range(place):
        after = current + following
        current = following
        following = after
    return current


for place in range(5, 26, 5):
    print(f"{place:2}{fibonacci(place):8}")
