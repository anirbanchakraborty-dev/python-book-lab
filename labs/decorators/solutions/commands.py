"""A decorator that writes functions down under a name of your choice."""

commands = {}


def command(name):
    def decorator(function):
        commands[name] = function
        return function

    return decorator


@command("add")
def add(first, second):
    return first + second


@command("times")
def multiply(first, second):
    return first * second


for line in ["add 2 3", "times 4 5", "divide 6 2"]:
    name, first, second = line.split()
    if name in commands:
        print(line, "=", commands[name](int(first), int(second)))
    else:
        print(line, "is unknown. There are", ", ".join(commands))
print("still an ordinary function:", multiply(2, 2))
