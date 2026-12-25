READ = 0b001
WRITE = 0b010
SHARE = 0b100

rights = READ | SHARE
print(f"{rights:03b}")
print("may write:", rights & WRITE != 0)

rights = rights | WRITE
print(f"{rights:03b} after adding write")
rights = rights & ~SHARE
print(f"{rights:03b} after taking share away")
rights = rights ^ READ
print(f"{rights:03b} after switching read over")
