import random


def ask_guess(lowest, highest):
    """Ask until the answer is a whole number in the range, and return it."""
    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please type a whole number.")
            continue
        if lowest <= guess <= highest:
            return guess
        print(f"Please stay between {lowest} and {highest}.")


random.seed(5)
number = random.randint(1, 100)
guess = ask_guess(1, 100)
while guess != number:
    print("Too low." if guess < number else "Too high.")
    guess = ask_guess(1, 100)
print("Right.")
