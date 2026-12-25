def read_setting(line):
    """Return the name and the number in a line such as volume=7."""
    name, value = line.split("=")
    try:
        return name, int(value)
    except ValueError as error:
        raise ValueError(f"the setting {name} needs a whole number") from error


print(read_setting("volume=7"))
print(read_setting("volume=loud"))
