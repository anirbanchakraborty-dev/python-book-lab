import re

text = "cat cot c.t cut"
print(re.findall(r"c.t", text))
print(re.findall(r"c\.t", text))
print(re.escape("3.50 (new)"))
print(re.search(re.escape("3.50 (new)"), "Tea 3.50 (new)").group())
