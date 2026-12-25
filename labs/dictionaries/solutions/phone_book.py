numbers = {"mum": "555 0101", "dentist": "555 0127"}

while name := input("Name, or Enter to stop: ").strip().lower():
    if name in numbers:
        print(numbers[name])
    else:
        print("That name is new.")
        number = input("Number, or Enter to skip: ").strip()
        if number:
            numbers[name] = number

print("Names in the book:", len(numbers))
