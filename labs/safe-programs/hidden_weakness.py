"""Hides the weakness behind a list of forbidden words, which is not enough."""

FORBIDDEN = ["import", "open", "prices"]

prices = {"tea": 30, "samosa": 15}


def calculate(text):
    for word in FORBIDDEN:
        if word in text:
            return f"refused, because it has the word {word}"
    return eval(text)


for typed in [
    "2 + 3 * 4",
    'open("diary.txt").read()',
    'getattr(__builtins__, "op" + "en")("diary.txt").read()',
    'globals()["pri" + "ces"].clear()',
]:
    print("typed:", typed)
    print("   =", str(calculate(typed)).strip())
print("the prices at the end:", prices)
