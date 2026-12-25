"""Uses bisect, the halving search that comes with Python."""

from bisect import bisect_left, bisect_right, insort

marks = [4, 6, 6, 6, 9]
for wanted in [6, 7, 3, 10]:
    left, right = bisect_left(marks, wanted), bisect_right(marks, wanted)
    print(f"{wanted}: left {left}, right {right}, so it is there {right - left} times")


def find(numbers, wanted):
    """Return the first position of the number, or None if it is not there."""
    position = bisect_left(numbers, wanted)
    if position < len(numbers) and numbers[position] == wanted:
        return position
    return None


print("find 6:", find(marks, 6))
print("find 7:", find(marks, 7))
print("find 10:", find(marks, 10))

insort(marks, 7)
print("7 put in its place:", marks)

runners = [("Mei", 51), ("Omar", 54), ("Anna", 58)]
place = bisect_left(runners, 55, key=lambda runner: runner[1])
print("a time of 55 seconds would be at position", place)
