"""Predicts which parent wins when two of them have the same name."""


class Device:
    def sound(self):
        return "silence"

    def power(self):
        return "battery"


class Clock(Device):
    def sound(self):
        return "tick"


class Radio(Device):
    def sound(self):
        return "music"

    def power(self):
        return "cable"


class ClockRadio(Clock, Radio):
    pass


class RadioClock(Radio, Clock):
    pass


for cls in [ClockRadio, RadioClock]:
    print(cls.__name__)
    print("  order:", ", ".join(parent.__name__ for parent in cls.__mro__))
    print("  sound:", cls().sound())
    print("  power:", cls().power())
