"""Draws what each drink sold as bars, and saves the picture."""

import matplotlib

matplotlib.use("Agg")  # draw into a file, and open no window

import matplotlib.pyplot as plt

from look_at_picture import look_at

drinks = ["tea", "coffee", "milk"]
sold = [56, 40, 15]

figure, axes = plt.subplots(figsize=(6, 4))
bars = axes.bar(drinks, sold, color="tab:green")
axes.bar_label(bars)
axes.set_title("Cups sold in four days")
axes.set_ylabel("Cups")
axes.set_ylim(0, 65)
figure.savefig("drinks.png", dpi=100)

print("heights of the bars:", [int(bar.get_height()) for bar in bars])
print("the axis begins at", int(axes.get_ylim()[0]))
look_at("drinks.png", ["tab:green"])
