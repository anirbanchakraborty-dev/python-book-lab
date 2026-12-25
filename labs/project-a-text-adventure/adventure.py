def describe(room):
    """Return the words that describe a room."""
    if room == "hall":
        return "You are in the hall. Ways lead north and east."
    elif room == "kitchen":
        return "You are in the kitchen. Ways lead west and south."
    elif room == "cellar":
        return "You are in the cellar. A way leads north."
    elif room == "garden":
        return "You are in the garden. A way leads south, and a gate north."
    elif room == "road":
        return "You are on the road, and free."


def next_room(room, direction):
    """Return the room that lies in a direction, or "" if there is no way."""
    if room == "hall":
        if direction == "north":
            return "garden"
        elif direction == "east":
            return "kitchen"
    elif room == "kitchen":
        if direction == "west":
            return "hall"
        elif direction == "south":
            return "cellar"
    elif room == "cellar":
        if direction == "north":
            return "kitchen"
    elif room == "garden":
        if direction == "south":
            return "hall"
        elif direction == "north":
            return "road"
    return ""


def ask_direction():
    """Ask until the answer is a direction or quit, and return it."""
    while True:
        answer = input("Which way? ").strip().lower()
        if answer == "north" or answer == "south":
            return answer
        if answer == "east" or answer == "west" or answer == "quit":
            return answer
        print("Please type north, south, east, west or quit.")


def main():
    """Play the game from the hall to the road."""
    room = "hall"
    has_key = False
    print(describe(room))

    while room != "road":
        direction = ask_direction()
        if direction == "quit":
            print("You sit down and wait for morning.")
            break

        new_room = next_room(room, direction)
        if new_room == "":
            print("There is no way there.")
        elif new_room == "road" and not has_key:
            print("The gate is locked. It needs a key.")
        else:
            room = new_room
            print(describe(room))
            if room == "cellar" and not has_key:
                has_key = True
                print("You find a key and take it.")


main()
