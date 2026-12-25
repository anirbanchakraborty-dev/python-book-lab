import re

text = "tea, green tea, coffee, black coffee"
print(re.findall(r"tea|coffee", text))
print(re.findall(r"(?:green|black) (?:tea|coffee)", text))
