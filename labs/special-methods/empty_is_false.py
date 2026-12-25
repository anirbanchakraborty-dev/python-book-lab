class GuestList:
    """People invited to a party."""

    def __init__(self, names):
        self._names = list(names)

    def __len__(self):
        return len(self._names)


for party in [GuestList(["Anna"]), GuestList([])]:
    if party:
        print("Someone is coming.")
    else:
        print("Nobody is coming.")
