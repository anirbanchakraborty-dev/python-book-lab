"""Serves a customer when nobody is waiting."""

from collections import deque

waiting = deque(["Anna"])
print(waiting.popleft())
print(waiting.popleft())
