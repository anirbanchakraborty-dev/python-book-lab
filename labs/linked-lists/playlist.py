"""Changes a playlist with every operation of the linked list."""

from linked_list import LinkedList

songs = LinkedList(["Lamp", "Home"])
print("start:           ", songs)
songs.add_first("Rain")
print("Rain in front:   ", songs)
songs.insert_after(songs.find("Rain"), "Coast")
print("Coast put behind:", songs)
songs.insert_after(songs.find("Home"), "Kite")
print("Kite at the end: ", songs)
print("place 2 holds    ", songs.read(2))
print("Lamp removed:    ", songs.remove("Lamp"), songs)
print("Rain removed:    ", songs.remove("Rain"), songs)
print("Moon removed:    ", songs.remove("Moon"), songs)
songs.reverse()
print("reversed:        ", songs)
print("Moon found:      ", songs.find("Moon"))
try:
    songs.read(3)
except IndexError as error:
    print("Refused:         ", error)
