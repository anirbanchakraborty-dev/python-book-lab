class Thermostat:
    """Decides whether the heating of one room is on."""

    lowest = 5
    highest = 30

    def __init__(self, room, target=20):
        self.room = room
        self.set_target(target)

    def set_target(self, target):
        """Set the temperature that the room should have."""
        if not self.lowest <= target <= self.highest:
            raise ValueError(f"choose from {self.lowest} to {self.highest}")
        self.target = target

    def is_heating(self, measured):
        """Say whether the heating is on at a measured temperature."""
        return measured < self.target


kitchen = Thermostat("kitchen")
bedroom = Thermostat("bedroom", 17)
for room in [kitchen, bedroom]:
    for measured in [16, 18]:
        state = "on" if room.is_heating(measured) else "off"
        print(f"{room.room} at {measured}: {state}")

try:
    kitchen.set_target(45)
except ValueError as error:
    print("Refused:", error)
print(kitchen.target)
