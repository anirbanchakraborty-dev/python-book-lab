"""Adds sorted numbers to a search tree, which turns it into a chain."""

from search_tree import SearchTree, draw

chain = SearchTree([1, 2, 3, 4, 5, 6, 7])
print(draw(chain.top))
print("height", chain.height())

print()
print(f"{'items':>6} {'height':>7} {'visited to find the last':>25}")
for size in [10, 100, 1000]:
    chain = SearchTree(range(size))
    assert size - 1 in chain
    print(f"{size:>6,} {chain.height():>7} {chain.visited:>25,}")
