def fibonacci(place):
    """Return the number at a place in 0, 1, 1, 2, 3, 5, 8 and so on."""
    if place < 2:
        return place
    return fibonacci(place - 1) + fibonacci(place - 2)


def calls(place):
    """Return how many calls fibonacci() makes for a place, itself included."""
    if place < 2:
        return 1
    return 1 + calls(place - 1) + calls(place - 2)


for place in range(5, 26, 5):
    print(f"{place:2}{fibonacci(place):8}{calls(place):8} calls")
