"""Visits a long chain by recursion, one call inside another for each item."""

from search_tree import SearchTree, in_order

for size in [500, 5000]:
    chain = SearchTree(range(size))
    try:
        print(size, "items visited:", len(in_order(chain.top)))
    except RecursionError:
        print(size, "items: RecursionError")
