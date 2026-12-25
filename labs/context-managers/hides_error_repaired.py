"""The same report without return True, so the error is seen."""


class Report:
    def __enter__(self):
        print("report starts")
        return self

    def __exit__(self, kind, error, trace):
        print("report ends")


amounts = {"rent": 900}
total = 0
with Report():
    total += amounts["rent"]
    total += amounts["fod"]
print("total:", total)
