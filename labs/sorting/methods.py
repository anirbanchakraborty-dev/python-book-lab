"""Four ways to sort. Each returns a new list and compares only with <."""


def selection_sort(items):
    """Put the smallest item left in the next place, again and again."""
    items = list(items)
    for place in range(len(items) - 1):
        smallest = place
        for other in range(place + 1, len(items)):
            if items[other] < items[smallest]:
                smallest = other
        items[place], items[smallest] = items[smallest], items[place]
    return items


def insertion_sort(items):
    """Move each item to the left until the one before it is not larger."""
    items = list(items)
    for number in range(1, len(items)):
        item = items[number]
        place = number
        while place > 0 and item < items[place - 1]:
            items[place] = items[place - 1]
            place -= 1
        items[place] = item
    return items


def merge(left, right):
    """Return one sorted list from two. Of equal items, the left goes first."""
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if right[j] < left[i]:
            merged.append(right[j])
            j += 1
        else:
            merged.append(left[i])
            i += 1
    return merged + left[i:] + right[j:]


def merge_sort(items):
    """Sort each half, then merge the halves."""
    if len(items) < 2:
        return list(items)
    middle = len(items) // 2
    return merge(merge_sort(items[:middle]), merge_sort(items[middle:]))


def middle_place(low, high):
    """Choose the item in the middle as the dividing value."""
    return (low + high) // 2


def last_place(low, high):
    """Choose the last item as the dividing value."""
    return high


def quicksort(items, choose=middle_place):
    """Divide the items by one of them, then sort the two sides."""
    items = list(items)
    sort_part(items, 0, len(items) - 1, choose)
    return items


def sort_part(items, low, high, choose):
    """Sort the items from low to high in place."""
    if low >= high:
        return
    chosen = choose(low, high)
    items[chosen], items[high] = items[high], items[chosen]
    dividing = items[high]
    border = low
    for place in range(low, high):
        if items[place] < dividing:
            items[place], items[border] = items[border], items[place]
            border += 1
    items[high], items[border] = items[border], items[high]
    sort_part(items, low, border - 1, choose)
    sort_part(items, border + 1, high, choose)
