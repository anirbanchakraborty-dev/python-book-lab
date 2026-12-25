delays = [0, 12, 3, 0, 25, 7]

late_loop = []
for minutes in delays:
    if minutes > 5:
        late_loop.append(minutes)

late = [minutes for minutes in delays if minutes > 5]
print(late_loop)
print(late)
