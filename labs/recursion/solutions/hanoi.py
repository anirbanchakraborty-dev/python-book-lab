def move_tower(height, start, end, spare):
    """Print the moves that take a tower from one peg to another."""
    if height == 0:
        return
    move_tower(height - 1, start, spare, end)
    print(f"disc {height}: {start} to {end}")
    move_tower(height - 1, spare, end, start)


move_tower(3, "A", "C", "B")
