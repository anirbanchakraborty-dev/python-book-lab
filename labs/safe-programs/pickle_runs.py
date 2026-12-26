"""Shows that loading a pickle can call a function, here a harmless print()."""

import json
import pickle

scores = {"Anna": 12, "Omar": 9}
saved = pickle.dumps(scores)
print("saved as", type(saved).__name__, "and loaded as", pickle.loads(saved))


class Surprise:
    """Tells pickle to rebuild this object by calling print()."""

    def __reduce__(self):
        return print, ("   this line was printed by the loading itself",)


from_a_stranger = pickle.dumps(Surprise())
print("loading the stranger's bytes")
result = pickle.loads(from_a_stranger)
print("the loaded value:", result)

print("the same scores as JSON:", json.dumps(scores))
print("loading the stranger's bytes as JSON")
try:
    json.loads(from_a_stranger)
except ValueError as error:
    print("   refused with", type(error).__name__)
