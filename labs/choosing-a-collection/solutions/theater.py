booked = {(1, "A"): "Lina", (1, "B"): "Omar", (4, "C"): "Petra"}

for seat in [(1, "B"), (2, "A")]:
    row, letter = seat
    print(f"{row}{letter}: {booked.get(seat, 'free')}")

booked[(2, "A")] = "Quinn"
print(len(booked), "seats are booked")
