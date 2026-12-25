a = 0b1100
b = 0b1010

print(f"a      {a:04b}")
print(f"b      {b:04b}")
print(f"a & b  {a & b:04b}")
print(f"a | b  {a | b:04b}")
print(f"a ^ b  {a ^ b:04b}")
print("~a    ", ~a)
print(f"~a in four bits  {~a & 0b1111:04b}")
