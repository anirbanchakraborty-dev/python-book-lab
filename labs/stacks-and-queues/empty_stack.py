"""Takes one page more from a stack than was put on it."""

visited = ["home", "news", "weather"]
visited.pop()
visited.pop()
print("back to", visited[-1])
visited.pop()
visited.pop()
print("back to", visited[-1])
