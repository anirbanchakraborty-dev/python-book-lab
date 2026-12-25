answer = input("How many guests? ")
while not answer.isdecimal():
    print("Please type a whole number, such as 6.")
    answer = input("How many guests? ")

guests = int(answer)
print(f"Setting the table for {guests}.")
