"""Follows each value through a chain of three generators."""


def read(texts):
    for text in texts:
        print(f"read     {text!r}")
        yield text


def numbers(texts):
    for text in texts:
        if text.isdecimal():
            print(f"numbers  {text!r} becomes {int(text)}")
            yield int(text)
        else:
            print(f"numbers  {text!r} is left out")


def doubled(values):
    for value in values:
        print(f"doubled  {value} becomes {value * 2}")
        yield value * 2


for result in doubled(numbers(read(["7", "tea", "12"]))):
    print(f"for      gets {result}")
    print()
print("for      ends")
