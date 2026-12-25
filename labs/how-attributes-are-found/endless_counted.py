"""Shows which name the endless __getattr__ asks for each time."""

asked = []


class Settings:
    def __init__(self, values):
        self.values = values

    def __getattr__(self, name):
        asked.append(name)
        if len(asked) == 5:
            raise AttributeError("stopped after five questions")
        return self.value[name]


try:
    print(Settings({"size": 12}).size)
except AttributeError as error:
    print("AttributeError:", error)
print(asked)
