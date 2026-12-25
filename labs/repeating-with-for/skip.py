digits = ""

for character in "+1 (555) 010-0199":
    if not character.isdecimal():
        continue
    digits += character

print(digits)
