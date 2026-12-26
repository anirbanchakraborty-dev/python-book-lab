"""Takes every name away from eval(), and shows what can still be reached."""


def calculate(text):
    return eval(text, {"__builtins__": {}})


for typed in [
    "2 + 3 * 4",
    'open("diary.txt").read()',
    "().__class__.__base__",
    "().__class__.__base__.__subclasses__().__len__() > 100",
]:
    print("typed:", typed)
    try:
        print("   =", calculate(typed))
    except NameError as error:
        print("   NameError:", error)
