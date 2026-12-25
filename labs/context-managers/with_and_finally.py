"""Does the same work three times: with finally, by hand and with with."""


class Door:
    def __enter__(self):
        print("  the door opens")
        return self

    def __exit__(self, kind, error, trace):
        print("  the door shuts")


print("try and finally, written at every use")
print("  the door opens")
try:
    print("  the cat walks in")
finally:
    print("  the door shuts")

print("What with does, by hand")
door = Door()
door.__enter__()
try:
    print("  the cat walks in")
finally:
    door.__exit__(None, None, None)  # with an error, its details go here

print("with")
with Door():
    print("  the cat walks in")
