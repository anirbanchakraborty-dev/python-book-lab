"""Selects the items of an array that fit a condition."""

import numpy as np

temperatures = np.array([18, 25, 31, 22, 29, 16, 27])

warm = temperatures > 24
print("temperatures:", temperatures)
print("above 24:    ", warm)
print("chosen:      ", temperatures[warm])
print("how many:    ", warm.sum())
print("which places:", np.flatnonzero(warm))

pleasant = (temperatures > 20) & (temperatures < 28)
print("above 20 and below 28:", temperatures[pleasant])

chosen = temperatures[warm]
chosen[0] = 0
print("the chosen items are a copy, so the original stays:", temperatures)
temperatures[temperatures < 20] = 20
print("raised to at least 20:", temperatures)
