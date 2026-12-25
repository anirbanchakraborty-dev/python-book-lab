import re

LINE = re.compile(
    r"(?P<day>\d{4}-\d{2}-\d{2}) (?P<time>\d{2}:\d{2}:\d{2}) "
    r"(?P<level>[A-Z]+) (?P<message>.+)"
)

with open("server.txt", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        found = LINE.fullmatch(line.strip())
        if found is None:
            print(f"line {number} has another shape")
        elif found["level"] == "ERROR":
            print(f"{found['time']} {found['message']}")
