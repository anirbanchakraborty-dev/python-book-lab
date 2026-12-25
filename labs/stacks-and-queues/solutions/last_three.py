"""Keeps the last three temperatures and prints their average."""

from collections import deque

latest = deque(maxlen=3)
for temperature in [18, 21, 24, 27, 15]:
    latest.append(temperature)
    average = sum(latest) / len(latest)
    print(temperature, list(latest), f"{average:.1f}")
