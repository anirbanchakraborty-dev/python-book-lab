"""Shows that __getattr__ is asked only when the search fails."""


class Settings:
    """Values from a dictionary, read with a dot."""

    theme = "light"

    def __init__(self, values):
        self.values = values

    def __getattr__(self, name):
        print(f"  __getattr__ is asked for {name}")
        if name in self.values:
            return self.values[name]
        raise AttributeError(f"there is no setting called {name}")


settings = Settings({"size": 12, "theme": "dark"})
print("size")
print(" ", settings.size)
print("theme, which the class has")
print(" ", settings.theme)
print("color")
try:
    print(settings.color)
except AttributeError as error:
    print("  AttributeError:", error)
