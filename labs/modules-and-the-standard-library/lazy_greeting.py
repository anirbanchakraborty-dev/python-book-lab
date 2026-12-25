import sys

lazy import greeting

print("The import line has run.")
print("Loaded yet:", "greeting" in sys.modules)
print(greeting.greet("Mira"))
print("Loaded now:", "greeting" in sys.modules)
