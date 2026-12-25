"""Prints documents in the order in which they were sent, a page a minute."""

from collections import deque

# The minute at which a document is sent, its name and its pages.
sent = deque([(0, "letter", 2), (1, "tickets", 3), (2, "recipe", 1), (9, "map", 2)])
waiting = deque()
minute = 0

while sent or waiting:
    while sent and sent[0][0] <= minute:
        waiting.append(sent.popleft())
    if not waiting:
        print(f"minute {minute}: nothing to print")
        minute = sent[0][0]
        continue
    came, name, pages = waiting.popleft()
    print(f"minute {minute}: {name}, pages: {pages}, waited {minute - came}")
    minute = minute + pages
print(f"minute {minute}: done")
