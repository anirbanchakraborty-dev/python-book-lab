from datetime import datetime, timedelta, timezone

here = timezone(timedelta(hours=1))
there = timezone(timedelta(hours=-3))

takeoff = datetime(2027, 1, 14, 22, 15, tzinfo=here)
landing = datetime(2027, 1, 15, 6, 5, tzinfo=there)

minutes = int((landing - takeoff).total_seconds()) // 60
hours, minutes = divmod(minutes, 60)
print(f"The flight takes {hours} h {minutes} min.")
print("At landing the clock at home shows", landing.astimezone(here).time())
