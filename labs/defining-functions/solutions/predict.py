def knock():
    print("knock")


def visit():
    print("walk to the door")
    knock()
    knock()
    print("wait")


print("start")
visit()
knock()
print("end")
