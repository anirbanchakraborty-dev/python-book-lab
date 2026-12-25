"""Changes the urgency of a patient, and skips the old entry later."""

import heapq


class WaitingRoom:
    """Patients by urgency. Only the newest entry of a patient counts."""

    def __init__(self):
        self._entries = []
        self._urgency = {}
        self._number = 0

    def set_urgency(self, name, urgency):
        """Add a patient, or change the urgency of one who waits."""
        self._number = self._number + 1
        self._urgency[name] = (urgency, self._number)
        heapq.heappush(self._entries, (urgency, self._number, name))

    def take(self):
        """Return the next patient, or None when nobody waits."""
        while self._entries:
            urgency, number, name = heapq.heappop(self._entries)
            if self._urgency.get(name) == (urgency, number):
                del self._urgency[name]
                return name
            print(f"  old entry of {name} skipped")
        return None


room = WaitingRoom()
room.set_urgency("Anna", 3)
room.set_urgency("Omar", 2)
room.set_urgency("Leo", 1)
room.set_urgency("Anna", 1)
room.set_urgency("Leo", 4)
for turn in range(4):
    print(room.take())
