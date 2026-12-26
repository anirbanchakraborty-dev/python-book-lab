"""Draws each day against the next, to see whether warm days come together."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from year_file import read_year

months, temperatures = read_year()
july = temperatures[months == 7]
mean = july.mean()
today, tomorrow = july[:-1], july[1:]

figure, axes = plt.subplots(figsize=(5, 5), layout="constrained")
dots = axes.scatter(today, tomorrow, color="tab:blue")
axes.axvline(mean, color="gray")
axes.axhline(mean, color="gray")
axes.set_title("July, each day and the next")
axes.set_xlabel("Temperature of one day, °C")
axes.set_ylabel("Temperature of the next day, °C")
figure.savefig("july.png", dpi=100)

same_side = (today > mean) == (tomorrow > mean)
print("dots:", len(dots.get_offsets()))
print(f"mean of July: {mean:.1f}")
print("days followed by one on the same side of the mean:", same_side.sum())
print("days followed by one on the other side:", (~same_side).sum())
