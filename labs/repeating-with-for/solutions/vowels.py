text = input("Text: ")
vowels = 0

for letter in text.lower():
    if letter in "aeiou":
        vowels += 1

print("Vowels:", vowels)
