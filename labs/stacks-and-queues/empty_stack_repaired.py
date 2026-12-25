"""Asks whether there is a page to go back to before taking one."""

visited = ["home", "news", "weather"]
for press in range(4):
    if len(visited) > 1:
        visited.pop()
        print("back to", visited[-1])
    else:
        print("there is no earlier page")
