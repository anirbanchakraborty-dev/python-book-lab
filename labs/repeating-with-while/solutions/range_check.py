answer = input("A number from 1 to 10: ")
while not answer.isdecimal() or not 1 <= int(answer) <= 10:
    print("That is not a whole number from 1 to 10.")
    answer = input("A number from 1 to 10: ")

number = int(answer)
print("Thank you for", number)
