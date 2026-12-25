import sys
from importlib.metadata import version

print("In an environment:", sys.prefix != sys.base_prefix)
print("Version of tabulate:", version("tabulate"))
