import re

text = "Room B12, seat 7-C, tel. 555 0142"

for pattern in [r"[ABC]", r"[A-Z]", r"[A-Za-z]+", r"[^A-Za-z0-9 ]", r"\d+", r"\w+", r"\s"]:
    print(f"{pattern:<16}{re.findall(pattern, text)}")
