"""Finds where a value belongs, so that the list stays sorted."""


def place_to_insert(numbers, new):
    """Return the position after every number that is not larger."""
    low = 0
    high = len(numbers)
    while low < high:
        middle = (low + high) // 2
        if numbers[middle] <= new:
            low = middle + 1
        else:
            high = middle
    return low


if __name__ == "__main__":
    queue = []
    for number in [23, 8, 42, 8, 99, 1]:
        place = place_to_insert(queue, number)
        queue.insert(place, number)
        print(f"{number} goes to position {place}: {queue}")
