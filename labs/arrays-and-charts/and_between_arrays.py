"""Joins two conditions with and, which arrays do not accept."""

import numpy as np

temperatures = np.array([18, 25, 31, 22, 29, 16, 27])
pleasant = temperatures > 20 and temperatures < 28
print(temperatures[pleasant])
