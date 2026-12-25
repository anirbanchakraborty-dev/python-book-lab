import re

text = "Open 08:30 to 17:45, not at 24:10 or 9:75. The bell rings at 23:59."
print(re.findall(r"\d{2}:\d{2}", text))
print(re.findall(r"\b(?:[01]\d|2[0-3]):[0-5]\d\b", text))
