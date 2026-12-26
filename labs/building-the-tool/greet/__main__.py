"""Shows which file python3 -m starts."""

from greet.words import greeting

print("__main__.py runs, and its name is", __name__)
print(greeting("Asha"))
