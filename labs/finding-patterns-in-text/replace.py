import re

text = "The race moved from 2027-05-08 to 2027-05-15."
print(re.sub(r"\d{4}-\d{2}-\d{2}", "a later day", text))
print(re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3.\2.\1", text))
print(re.sub(r"\s+", " ", "too   many \n  spaces"))
