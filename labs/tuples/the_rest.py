finish = ["Sana", "Tom", "Ines", "Raj", "Kofi"]

winner, *others = finish
print(winner)
print(others)

first, second, *others = finish
print(second, others)

*others, last = finish
print(last, others)
