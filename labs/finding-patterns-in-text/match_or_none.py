import re

found = re.search(r"\d{4}-\d{2}-\d{2}", "Order ropes before 2027-04-02.")
print(found)
print(found.group())
print(found.start(), found.end())

print(re.search(r"\d{4}-\d{2}-\d{2}", "Order ropes soon."))
