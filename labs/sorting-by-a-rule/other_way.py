hills = [("Beacon", 412), ("Tor", 285), ("Ridge", 530)]

print(sorted(hills, key=lambda hill: hill[1], reverse=True))
hills.sort(key=lambda hill: hill[0])
print(hills)
