import re

for line in ["Paid on 2027-04-02", "Paid in cash"]:
    found = re.search(r"\d{4}-\d{2}-\d{2}", line)
    print(found.group())
