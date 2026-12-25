import random
import time


def chance_of_rain() -> int:
    """Return the chance of rain in percent. This stands for a slow service."""
    time.sleep(2)
    return random.randint(0, 100)


def advice() -> str:
    """Say whether to take an umbrella today."""
    if chance_of_rain() >= 50:
        return "Take an umbrella."
    return "Leave the umbrella at home."


if __name__ == "__main__":
    print(advice())
