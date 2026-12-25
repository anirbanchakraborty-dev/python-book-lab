import tomllib

TEXT = """
volume = 7
speed = 1.5
name = "7"
sizes = [1, 2]
"""

for name, value in tomllib.loads(TEXT).items():
    print(f"{name:<8}{type(value).__name__}")
