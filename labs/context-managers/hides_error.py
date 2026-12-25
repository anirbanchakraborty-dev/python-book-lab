"""An __exit__ that returns True and so hides an error."""


class Report:
    def __enter__(self):
        print("report starts")
        return self

    def __exit__(self, kind, error, trace):
        print("report ends")
        return True


amounts = {"rent": 900}
total = 0
with Report():
    total += amounts["rent"]
    total += amounts["fod"]
    print("this line is never reached")
print("total:", total)
