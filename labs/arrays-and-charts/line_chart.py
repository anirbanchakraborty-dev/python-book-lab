"""Draws a week of temperatures as a line, and saves the picture."""

import matplotlib

matplotlib.use("Agg")  # draw into a file, and open no window

import matplotlib.pyplot as plt

from look_at_picture import look_at

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
temperatures = [18, 25, 31, 22, 29, 16, 27]

figure, axes = plt.subplots(figsize=(6, 4))
axes.plot(days, temperatures, color="tab:blue", marker="o")
axes.set_title("One week in May")
axes.set_ylabel("Temperature, °C")
axes.set_ylim(0, 35)
figure.savefig("week.png", dpi=100)

look_at("week.png", ["tab:blue", "tab:red"])
