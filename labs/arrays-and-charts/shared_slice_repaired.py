"""Copies a slice before changing it, so the original stays as it was."""

import numpy as np

temperatures = np.array([18, 25, 31, 22, 29])
middle = temperatures[1:4].copy()
middle[0] = 0
print("the copy:", middle)
print("the array afterwards:", temperatures)
print("the copy shares the array's data:", np.shares_memory(middle, temperatures))
