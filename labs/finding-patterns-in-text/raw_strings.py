import re

print(len("\b"), len(r"\b"))
print(re.findall("\bcat\b", "a cat"))
print(re.findall(r"\bcat\b", "a cat"))
print(re.findall("\\bcat\\b", "a cat"))
