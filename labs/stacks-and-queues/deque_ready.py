"""Uses Python's deque, which adds and takes at both of its ends."""

from collections import deque

line = deque(["Anna", "Omar"])
line.append("Leo")
print(line)
print(line.popleft(), "leaves", line)
line.appendleft("Maya")
print("Maya is let in first", line)
print(line.pop(), "gives up", line)
print(len(line), line[0], "Omar" in line)
