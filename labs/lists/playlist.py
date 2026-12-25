songs = ["Rain", "Lanterns", "Home"]
print(songs)

songs.append("Ferry")
print("append:", songs)

songs.insert(1, "Dawn")
print("insert:", songs)

last = songs.pop()
print("pop:   ", songs, "and gives", last)

first = songs.pop(0)
print("pop(0):", songs, "and gives", first)

songs.remove("Lanterns")
print("remove:", songs)

del songs[0]
print("del:   ", songs)
