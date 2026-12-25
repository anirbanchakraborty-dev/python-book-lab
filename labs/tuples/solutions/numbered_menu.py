dishes = [("Soup", 6), ("Curry", 11), ("Pancakes", 8)]

for number, (dish, price) in enumerate(dishes, start=1):
    print(f"{number}  {dish:<10}{price:>3}")

answer = input("Your choice: ")
while not (answer.isdecimal() and 1 <= int(answer) <= len(dishes)):
    print(f"Please type a number from 1 to {len(dishes)}.")
    answer = input("Your choice: ")

dish, price = dishes[int(answer) - 1]
print(f"{dish}, that is {price} dollars.")
