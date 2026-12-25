import re

text = "The cat sat. A catalog, a cat."
print(re.findall(r"cat", text))
print(re.findall(r"\bcat\b", text))
print(re.search(r"^cat", text))

for answer in ["1234", "12345", "a1234"]:
    print(answer, bool(re.search(r"\d{4}", answer)), bool(re.fullmatch(r"\d{4}", answer)))
