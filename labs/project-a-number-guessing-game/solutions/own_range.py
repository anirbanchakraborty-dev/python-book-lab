import random

answer = input("Highest number: ")
while not answer.isdecimal() or int(answer) < 2:
    print("Please type a whole number, 2 or more.")
    answer = input("Highest number: ")
highest = int(answer)

random.seed(2)
number = random.randint(1, highest)
guess = 0

while guess != number:
    guess = int(input(f"Your guess, 1 to {highest}: "))
    if guess < number:
        print("Too low.")
    elif guess > number:
        print("Too high.")

print("Right.")
