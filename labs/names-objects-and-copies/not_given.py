NOT_GIVEN = sentinel("NOT_GIVEN")


def set_alarm(day, time=NOT_GIVEN):
    """Say what happens to an alarm. The time None switches it off."""
    if time is NOT_GIVEN:
        print(day, "stays as it is")
    elif time is None:
        print(day, "is switched off")
    else:
        print(day, "is set to", time)


set_alarm("Monday", "6:30")
set_alarm("Tuesday", None)
set_alarm("Wednesday")
print(NOT_GIVEN)
