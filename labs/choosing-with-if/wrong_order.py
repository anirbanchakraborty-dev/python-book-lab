age = int(input("Age: "))

if age < 65:
    price = 12
elif age < 18:
    price = 8
elif age < 6:
    price = 0
else:
    price = 9

print(f"The ticket costs {price}.")
