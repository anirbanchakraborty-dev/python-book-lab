"""Print the trace of meter.py."""

print("| Line carried out | yesterday | today | used |")
print("| --- | --- | --- | --- |")
yesterday = 4182
print("| `yesterday = 4182` |", yesterday, "| | |")
today = 4195
print("| `today = 4195` |", yesterday, "|", today, "| |")
used = today - yesterday
print("| `used = today - yesterday` |", yesterday, "|", today, "|", used, "|")
