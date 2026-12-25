import temperatures

names = [name for name in dir(temperatures) if not name.startswith("_")]
print(names)
print(temperatures.__doc__)
help(temperatures.fahrenheit)
