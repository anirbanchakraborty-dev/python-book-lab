import re

text = "The race moved from 2027-05-08 to 2027-05-15. Locker 2027 is free, boat 7 is not."

for pattern in [r"7", r"\d", r"\d\d", r"\d\d\d\d", r"\d\d\d\d-", r"\d{4}-\d{2}-\d{2}"]:
    print(f"{pattern:<20}{re.findall(pattern, text)}")
