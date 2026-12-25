import tomllib

try:
    tomllib.loads("title = Guess the number\ntries = 7\n")
except tomllib.TOMLDecodeError as error:
    print("TOMLDecodeError:", error)
