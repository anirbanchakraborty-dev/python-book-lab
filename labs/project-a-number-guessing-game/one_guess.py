import random

random.seed(2)
number = random.randint(1, 100)

guess = int(input("Your guess: "))

if guess < number:
    print("Too low.")
elif guess > number:
    print("Too high.")
else:
    print("Right.")
