"""Cuts any collection into pages of ten items."""


def pages(items, size=10):
    page = []
    for item in items:
        page.append(item)
        if len(page) == size:
            yield page
            page = []
    if page:
        yield page


for number, page in enumerate(pages(range(1, 24)), start=1):
    print(f"page {number}: {page}")
print("exactly 20 items:", len(list(pages(range(20)))), "pages")
print("no items:", len(list(pages([]))), "pages")
