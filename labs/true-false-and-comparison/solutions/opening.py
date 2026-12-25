hour = int(input("Hour, 0 to 23: "))
open_now = 9 <= hour < 12 or 14 <= hour < 18
print("Open:", open_now)
