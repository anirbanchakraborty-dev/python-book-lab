"""Draws one dot for each day, to see whether warm days sell less tea."""

import matplotlib

matplotlib.use("Agg")  # draw into a file, and open no window

import matplotlib.pyplot as plt
import numpy as np

from look_at_picture import look_at

temperatures = np.array([18, 25, 31, 22, 29, 16, 27, 20, 33, 24])
cups = np.array([61, 48, 30, 52, 37, 66, 41, 58, 28, 47])

figure, axes = plt.subplots(figsize=(6, 4))
dots = axes.scatter(temperatures, cups, color="tab:orange")
axes.set_title("Tea on ten days")
axes.set_xlabel("Temperature, °C")
axes.set_ylabel("Cups of tea")
figure.savefig("tea.png", dpi=100)

print("dots:", len(dots.get_offsets()))
print("mean cups on days above 24:", cups[temperatures > 24].mean())
print("mean cups on the other days:", cups[temperatures <= 24].mean())
look_at("tea.png", ["tab:orange"])
