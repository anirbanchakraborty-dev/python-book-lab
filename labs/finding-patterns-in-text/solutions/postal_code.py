import re


def is_code(text):
    """Say whether a text is a code such as 4821 KM: four digits, two capitals."""
    return re.fullmatch(r"[1-9][0-9]{3} ?[A-Z]{2}", text) is not None


for text in ["4821 KM", "4821KM", "0821 KM", "4821 km", "4821 KMX", "482 KM"]:
    print(f"{text:<10}{is_code(text)}")
