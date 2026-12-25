"""Finds the first of several equal values by halving."""


def first_of_equal(numbers, wanted):
    """Return the first position of the number, or None if it is not there."""
    low = 0
    high = len(numbers) - 1
    found = None
    while low <= high:
        middle = (low + high) // 2
        if numbers[middle] < wanted:
            low = middle + 1
        else:
            if numbers[middle] == wanted:
                found = middle
            high = middle - 1
    return found


if __name__ == "__main__":
    marks = [4, 6, 6, 6, 6, 6, 9]
    for wanted in [6, 4, 9, 7]:
        print(wanted, first_of_equal(marks, wanted))
    same = [6] * 1000
    print("first of 1,000 equal values:", first_of_equal(same, 6))
