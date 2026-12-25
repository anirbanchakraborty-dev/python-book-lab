"""Counts the most looks each way of searching or comparing can take."""

from tables import show


def halvings(names):
    looks = 0
    while names > 0:
        looks = looks + 1
        names = names // 2
    return looks


rows = []
for names in [10, 1000, 1000000]:
    pairs = names * (names - 1) // 2
    rows.append([f"{names:,}", f"{names:,}", halvings(names), f"{pairs:,}"])
show(["Names", "From the start", "From the middle", "Every pair"], rows)
