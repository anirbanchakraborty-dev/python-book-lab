print("| `a` | `b` | `not (a and b)` | `not a or not b` |")
print("| --- | --- | --- | --- |")
a = False
b = False
print(f"| {a} | {b} | {not (a and b)} | {not a or not b} |")
b = True
print(f"| {a} | {b} | {not (a and b)} | {not a or not b} |")
a = True
b = False
print(f"| {a} | {b} | {not (a and b)} | {not a or not b} |")
b = True
print(f"| {a} | {b} | {not (a and b)} | {not a or not b} |")
