"""Guesses the number that a person is thinking of."""


def middle(low: int, high: int) -> int:
    """Return the guess that leaves about half of the numbers."""
    return (low + high) // 2


def narrow(low: int, high: int, answer: str) -> tuple[int, int]:
    """Return the lowest and highest number still possible after an answer."""
    guess = middle(low, high)
    if answer == "low":
        return guess + 1, high
    if answer == "high":
        return low, guess - 1
    return guess, guess


def ask_about(guess: int) -> str:
    """Ask until the answer is one of the three words, and return it."""
    while True:
        answer = input(f"Is it {guess}? low, high or right: ")
        if answer in ["low", "high", "right"]:
            return answer
        print("Please answer low, high or right.")


def main() -> None:
    """Guess until the number is found, or until no number is left."""
    print("Think of a number from 1 to 100.")
    low, high = 1, 100
    tries = 0
    while low <= high:
        answer = ask_about(middle(low, high))
        tries += 1
        if answer == "right":
            print(f"Found. Tries: {tries}")
            return
        low, high = narrow(low, high, answer)
    print("No number fits those answers.")


if __name__ == "__main__":
    main()
