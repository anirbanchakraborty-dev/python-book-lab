import random
import sys
from pathlib import Path

import temperatures

print("Searched first:", sys.path[0])
print("My own module: ", temperatures.__file__)
print("Python's module is another", Path(random.__file__).name)
print("Already loaded:", "temperatures" in sys.modules)
