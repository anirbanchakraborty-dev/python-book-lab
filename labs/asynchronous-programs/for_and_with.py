"""An async with block and an async for loop, beside a clock that ticks."""

import asyncio


class Station:
    """Stand in for a weather station that answers slowly."""

    async def __aenter__(self):
        await asyncio.sleep(0.2)
        print("connected")
        return self

    async def __aexit__(self, kind, error, trace):
        await asyncio.sleep(0.2)
        print("connection closed")

    async def readings(self):
        for degrees in [18, 21, 19]:
            await asyncio.sleep(0.4)
            yield degrees


async def measure():
    async with Station() as station:
        async for degrees in station.readings():
            print(degrees, "degrees")


async def clock():
    for tick in range(1, 4):
        await asyncio.sleep(0.4)
        print("          tick", tick)


async def main():
    async with asyncio.TaskGroup() as group:
        group.create_task(measure())
        group.create_task(clock())


asyncio.run(main())
