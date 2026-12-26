"""Changes a week from Celsius to Fahrenheit without a loop."""

import numpy as np

celsius = np.array([18, 25, 31, 22, 29, 16, 27])
fahrenheit = celsius * 9 / 5 + 32
print("Celsius:   ", celsius)
print("Fahrenheit:", fahrenheit)
print("days above 80:", (fahrenheit > 80).sum())
