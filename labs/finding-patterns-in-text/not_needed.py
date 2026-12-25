import re

line = "bread;2.40;fresh.today"
parts = re.findall(r"([^;]*)(?:;|$)", line)
print(parts)
print(bool(re.search(r"fresh.today", "bread;2.40;fresh today")))
