"""Keeps numbers in order without a tree, with a sorted list and bisect."""

from bisect import bisect_left, bisect_right, insort

numbers = []
for number in [50, 30, 70, 20, 40, 60, 80]:
    insort(numbers, number)
    print(f"add {number}: {numbers}")

place = bisect_left(numbers, 60)
print("60 is at place", place, numbers[place] == 60)
first = bisect_left(numbers, 35)
end = bisect_right(numbers, 70)
print("from 35 to 70:", numbers[first:end])
