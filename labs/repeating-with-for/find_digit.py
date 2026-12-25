password = input("New password: ")

for character in password:
    if character.isdecimal():
        print("It contains a digit.")
        break
else:
    print("Please add a digit.")
