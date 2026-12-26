"""Draws the year as a line, and the mean of each month as bars."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import image
from year_file import read_year

NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
NAMES += ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

months, temperatures = read_year()
means = np.array([temperatures[months == month].mean() for month in range(1, 13)])
week = np.array(
    [temperatures[day - 6 : day + 1].mean() for day in range(6, len(temperatures))]
)

figure, (upper, lower) = plt.subplots(2, 1, figsize=(8, 7), layout="constrained")
upper.plot(temperatures, color="lightgray", label="each day")
upper.plot(range(6, 365), week, color="tab:blue", label="mean of seven days")
upper.set_title("A year in an invented town")
upper.set_xlabel("Day of the year, from 0")
upper.set_ylabel("Temperature, °C")
upper.legend()
lower.bar(NAMES, means, color="tab:orange")
lower.set_ylabel("Mean of the month, °C")
figure.savefig("year.png", dpi=100)

for name, mean in zip(NAMES, means, strict=True):
    print(f"{name} {mean:5.1f} {'#' * round(mean)}")
print("points in the two lines:", [len(line.get_xdata()) for line in upper.lines])
print("bars:", len(lower.patches))
print("height, width of the picture:", image.imread("year.png").shape[:2])
