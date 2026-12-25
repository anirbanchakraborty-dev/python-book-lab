WORDS = {
    "hall": "You are in the hall. Ways lead north and east.",
    "kitchen": "You are in the kitchen. Ways lead west and south.",
    "cellar": "You are in the cellar. A way leads north.",
    "garden": "You are in the garden. A way leads south, and a gate north.",
    "road": "You are on the road, and free.",
}
WAYS = {
    "hall": {"north": "garden", "east": "kitchen"},
    "kitchen": {"west": "hall", "south": "cellar"},
    "cellar": {"north": "kitchen"},
    "garden": {"south": "hall", "north": "road"},
}


def ask_direction():
    """Ask until the answer is a direction or quit, and return it."""
    while True:
        answer = input("Which way? ").strip().lower()
        if answer in ["north", "south", "east", "west", "quit"]:
            return answer
        print("Please type north, south, east, west or quit.")


def main():
    """Play the game from the hall to the road."""
    room = "hall"
    has_key = False
    print(WORDS[room])

    while room != "road":
        direction = ask_direction()
        if direction == "quit":
            print("You sit down and wait for morning.")
            break

        new_room = WAYS[room].get(direction, "")
        if new_room == "":
            print("There is no way there.")
        elif new_room == "road" and not has_key:
            print("The gate is locked. It needs a key.")
        else:
            room = new_room
            print(WORDS[room])
            if room == "cellar" and not has_key:
                has_key = True
                print("You find a key and take it.")


main()
