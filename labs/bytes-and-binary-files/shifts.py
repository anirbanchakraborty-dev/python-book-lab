number = 0b0000_0101

for places in range(4):
    moved = number << places
    print(f"{number} << {places} is {moved:>2}  {moved:08b}")

print(f"40 >> 2 is {40 >> 2}")
print(f"41 >> 2 is {41 >> 2}")
