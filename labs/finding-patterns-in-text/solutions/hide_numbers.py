import re

text = "Call Ines at 555-0142 or 555 0178, room 12, before 2027."
print(re.sub(r"\b\d{3}[- ]\d{4}\b", "xxx-xxxx", text))
print(re.sub(r"\b\d{3}[- ](\d{2})\d{2}\b", r"xxx-\1xx", text))
