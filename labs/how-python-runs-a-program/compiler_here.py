"""Says whether this Python has the compiler that works while a program runs."""

import sys

print("Python", ".".join(map(str, sys.version_info[:3])))
print("the compiler is in this build:", sys._jit.is_available())
print("it is switched on:", sys._jit.is_enabled())
