"""Sorts marks from 0 to 10 by counting them, with no comparison of marks."""


def sort_by_counting(marks, highest):
    """Return the marks in order. Each is a whole number from 0 to highest."""
    counts = [0] * (highest + 1)
    for mark in marks:
        counts[mark] += 1
    result = []
    for mark, count in enumerate(counts):
        result.extend([mark] * count)
    return result


if __name__ == "__main__":
    marks = [7, 10, 3, 7, 0, 9, 7, 3]
    counts = [marks.count(mark) for mark in range(11)]
    print("counts for 0 to 10:", counts)
    print("in order:", sort_by_counting(marks, 10))
    print(f"steps for {len(marks)} marks: {len(marks)} + {len(counts)} + {len(marks)}")
