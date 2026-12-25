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


def main():
    """Walk from room to room, with no key and no checks yet."""
    room = "hall"
    print(describe(room))
    while room != "road" and room != "":
        room = next_room(room, input("Which way? "))
        print(describe(room))


main()
