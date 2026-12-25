import re

PATTERN = r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})"

found = re.search(PATTERN, "Order ropes before 2027-04-02.")
print(found["year"], found["month"], found["day"])
print(found.groupdict())
