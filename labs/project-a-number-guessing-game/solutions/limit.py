import random

random.seed(2)
number = random.randint(1, 100)
limit = 5

for attempt in range(1, limit + 1):
    guess = int(input(f"Guess {attempt} of {limit}: "))
    if guess == number:
        print("Right.")
        break
    if guess < number:
        print("Too low.")
    else:
        print("Too high.")
else:
    print("No guesses left. The number was", number)
