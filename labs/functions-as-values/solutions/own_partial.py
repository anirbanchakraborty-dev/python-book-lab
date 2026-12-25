"""A small partial, written with the two stars."""


def own_partial(function, *early, **early_names):
    def later(*args, **kwargs):
        return function(*early, *args, **{**early_names, **kwargs})

    return later


from_binary = own_partial(int, base=2)
print(from_binary("1010"))
print("a later argument wins:", from_binary("1010", base=10))

shout = own_partial(print, "NOTICE:", end="!\n")
shout("the shop closes at", 6)
