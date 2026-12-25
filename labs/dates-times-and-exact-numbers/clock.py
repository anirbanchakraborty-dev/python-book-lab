from datetime import datetime, timedelta

start = datetime(2027, 6, 19, 22, 40)
length = timedelta(hours=2, minutes=35)
end = start + length
print(end)
print(end.date(), end.time())
print(length)
print(length.total_seconds() / 60, "minutes")
