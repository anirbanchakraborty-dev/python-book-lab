"""Two objects that refer to each other, and the collector that finds them."""

import gc
import weakref


class Person:
    def __init__(self, name):
        self.name = name
        self.friend = None

    def __del__(self):
        print(f"    {self.name} is freed")


gc.disable()  # so that the collector runs only when it is called below

print("Without a cycle")
anna = Person("Anna")
watch = weakref.ref(anna)
print("the weak reference gives", watch().name)
del anna
print("the weak reference gives", watch())

print("With a cycle")
omar = Person("Omar")
maya = Person("Maya")
omar.friend = maya
maya.friend = omar
watch = weakref.ref(omar)
del omar, maya
print("no name is left, but", watch().name, "is still in memory")
print("gc.collect()")
gc.collect()
print("the weak reference gives", watch())
