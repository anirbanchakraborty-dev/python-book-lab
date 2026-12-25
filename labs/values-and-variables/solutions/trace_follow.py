"""Print the trace of follow.py."""

print("| Line carried out | a | b |")
print("| --- | --- | --- |")
a = 5
print("| `a = 5` |", a, "| |")
b = a + 1
print("| `b = a + 1` |", a, "|", b, "|")
a = b * 2
print("| `a = b * 2` |", a, "|", b, "|")
b = a - b
print("| `b = a - b` |", a, "|", b, "|")
