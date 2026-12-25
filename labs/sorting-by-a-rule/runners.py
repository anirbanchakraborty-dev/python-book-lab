runners = [("Sana", 754), ("Tom", 698), ("Ines", 731), ("Raj", 689)]


def time_of(runner):
    """Return a runner's time in seconds."""
    name, seconds = runner
    return seconds


ranked = sorted(runners, key=time_of)
for place, (name, seconds) in enumerate(ranked, start=1):
    print(f"{place}  {name:<5}{seconds // 60}:{seconds % 60:02}")
