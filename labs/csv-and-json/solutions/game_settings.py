import json

NAME = "game_settings.json"


def ask_highest():
    """Ask until the answer is a whole number above 1."""
    while True:
        try:
            highest = int(input("Highest number: "))
        except ValueError:
            highest = 0
        if highest > 1:
            return highest
        print("Please type a whole number above 1.")


def load_settings():
    """Return the saved settings, or ask for them when nothing usable is saved."""
    try:
        with open(NAME, encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"player": input("Player: "), "highest": ask_highest()}


settings = load_settings()
with open(NAME, "w", encoding="utf-8") as file:
    json.dump(settings, file, indent=2)

print(f"{settings['player']} plays from 1 to {settings['highest']}.")
