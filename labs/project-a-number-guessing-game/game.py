import random

random.seed(2)
number = random.randint(1, 100)
tries = 0
guess = 0

print("I have picked a number from 1 to 100.")

while guess != number:
    answer = input("Your guess: ")
    if not answer.isdecimal() or not 1 <= int(answer) <= 100:
        print("Please type a whole number from 1 to 100.")
        continue
    guess = int(answer)
    tries += 1
    if guess < number:
        print("Too low.")
    elif guess > number:
        print("Too high.")

print(f"Right. Tries: {tries}")
