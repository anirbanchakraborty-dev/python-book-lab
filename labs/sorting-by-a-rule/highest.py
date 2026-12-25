hills = [("Beacon", 412), ("Tor", 285), ("Ridge", 530)]

print(max(hills, key=lambda hill: hill[1]))
print(min(hills, key=lambda hill: hill[1]))
