squares = [number * number for number in range(1, 7)]
print(squares)

names = [name.strip().title() for name in [" lina", "OMAR ", "petra"]]
print(names)

marks = {"Ada": 71, "Bo": 38, "Chen": 55}
passed = [name for name, mark in marks.items() if mark >= 50]
print(passed)
