"""A __getattr__ that calls itself without end."""


class Settings:
    def __init__(self, values):
        self.values = values

    def __getattr__(self, name):
        return self.value[name]  # the attribute is called values


settings = Settings({"size": 12})
print(settings.size)
