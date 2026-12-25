def table(rows, headers):
    """Return rows as a text table, each column as wide as its longest entry."""
    lines = [headers] + [[str(entry) for entry in row] for row in rows]
    widths = [max(len(line[place]) for line in lines) for place in range(len(headers))]
    lines.insert(1, ["-" * width for width in widths])
    return "\n".join(
        "  ".join(entry.ljust(width) for entry, width in zip(line, widths)).rstrip()
        for line in lines
    )


print(table([["Heron", 6], ["Little Tern", 12]], ["boat", "seats"]))
