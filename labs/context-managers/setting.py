"""Changes a setting for a few lines and always puts it back."""

settings = {"language": "English", "size": 12}


class Changed:
    """Hold a new value for one setting while the with block runs."""

    def __init__(self, name, value):
        self.name = name
        self.value = value

    def __enter__(self):
        self.before = settings[self.name]
        settings[self.name] = self.value
        print(f"  enter: {self.name} is now {self.value}")
        return self

    def __exit__(self, kind, error, trace):
        settings[self.name] = self.before
        reason = "no error" if kind is None else kind.__name__
        print(f"  exit:  {self.name} is {self.before} again, {reason}")


print("before:", settings["language"])
with Changed("language", "Norwegian") as change:
    print("  inside:", settings["language"], "in place of", change.before)
print("after:", settings["language"])

print("\nWith an error inside")
try:
    with Changed("size", 20):
        print("  inside:", 100 / 0)
except ZeroDivisionError as error:
    print("caught outside:", error)
print("after:", settings["size"])
