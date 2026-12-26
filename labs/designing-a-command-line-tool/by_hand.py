"""Reads two options from sys.argv without help, to show what is missing."""

import sys

words = sys.argv[1:]
print("the words:", words)
log = words[0]
low = 10.0
if "--low" in words:
    low = float(words[words.index("--low") + 1])
print("log:", log)
print("low:", low)
