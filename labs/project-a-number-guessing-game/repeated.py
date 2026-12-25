import random

random.seed(2)
number = random.randint(1, 100)
guess = 0

while guess != number:
    guess = int(input("Your guess: "))
    if guess < number:
        print("Too low.")
    elif guess > number:
        print("Too high.")

print("Right.")
