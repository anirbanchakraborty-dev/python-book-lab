import re

found = re.search(r"(\d{4})-(\d{2})-(\d{2})", "Order ropes before 2027-04-02.")
print(found.group())
print(found.group(1), found.group(2), found.group(3))
year, month, day = found.groups()
print(f"{day}/{month}/{year}")

print(re.findall(r"(\w+) (\d+)", "Mira 12, Omar 9"))
