"""Counts the bytes behind a list of whole numbers and behind an array."""

import sys

import numpy as np

COUNT = 1000
numbers = [1000 + place for place in range(COUNT)]
values = np.array(numbers, dtype=np.int64)

arrows = sys.getsizeof(numbers) - sys.getsizeof([])
objects = sum(sys.getsizeof(number) for number in numbers)
print("list: one arrow for each item,", arrows // COUNT, "bytes or a little more")
print("list: one number object,", sys.getsizeof(numbers[0]), "bytes")
print("list: all the number objects,", f"{objects:,}", "bytes")
print("array: one number,", values.itemsize, "bytes")
print("array: all the numbers,", f"{values.nbytes:,}", "bytes")

print("item 500 of the array begins", 500 * values.itemsize, "bytes after item 0")
print("the kind of every number:", values.dtype)
