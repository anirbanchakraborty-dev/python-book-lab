import re

text = "Tea at four. More TEA at five, then tea again."
print(re.findall(r"tea", text))
print(re.findall(r"tea", text, re.IGNORECASE))
