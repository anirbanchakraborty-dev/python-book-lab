import re

text = "The the boat is in in the harbor, and that is that."
for found in re.finditer(r"\b(\w+) \1\b", text, re.IGNORECASE):
    print(f"{found.start():>3}: {found.group()}")
print(re.sub(r"\b(\w+) \1\b", r"\1", text, flags=re.IGNORECASE))
