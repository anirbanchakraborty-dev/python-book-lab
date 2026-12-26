"""Reads an environment variable, and gives one to another program."""

import os
import subprocess
import sys

print("SORT_FOLDER" in os.environ, os.environ.get("SORT_FOLDER"))
try:
    print(os.environ["SORT_FOLDER"])
except KeyError as error:
    print("KeyError:", error)

command = [sys.executable, "which_folder.py"]
subprocess.run(command)
subprocess.run(command, env=os.environ | {"SORT_FOLDER": "holiday"})
print("SORT_FOLDER" in os.environ)
