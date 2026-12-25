def read_numbers(name):
    """Return the numbers in a file, leaving out each line that is not one."""
    numbers = []
    try:
        with open(name, encoding="utf-8") as file:
            for place, line in enumerate(file, start=1):
                try:
                    numbers.append(float(line))
                except ValueError:
                    print(f"{name}, line {place}: left out {line.strip()}")
    except FileNotFoundError:
        print(f"There is no file called {name}.")
    return numbers


print(read_numbers("readings.txt"))
print(read_numbers("reading.txt"))
