class GuestList:
    """People invited to a party, whatever the capitals in a name."""

    def __init__(self, names):
        self._names = [name.lower() for name in names]

    def __len__(self):
        return len(self._names)

    def __contains__(self, name):
        return name.lower() in self._names


party = GuestList(["Anna", "Omar", "Mei"])
print(len(party))
print("ANNA" in party)
print("Leo" in party)
print("Leo" not in party)
