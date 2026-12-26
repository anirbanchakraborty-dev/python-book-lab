"""Changes a slice of an array, and the original changes with it."""

import numpy as np

numbers = [18, 25, 31, 22, 29]
part = numbers[1:4]
part[0] = 0
print("a list after its slice changed:  ", numbers)

temperatures = np.array([18, 25, 31, 22, 29])
middle = temperatures[1:4]
middle[0] = 0
print("the slice:", middle)
print("an array after its slice changed:", temperatures)
print("the slice shares the array's data:", np.shares_memory(middle, temperatures))
