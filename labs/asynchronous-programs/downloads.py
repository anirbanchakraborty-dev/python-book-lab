"""Waits for the five simulated downloads in one thread."""

import asyncio

from waiting import SECONDS, Chart


async def download(name, chart):
    chart.begin(name)
    await asyncio.sleep(SECONDS[name])
    chart.end(name)
    return f"the {name}"


async def in_turn():
    chart = Chart()
    for name in SECONDS:
        await download(name, chart)
    chart.draw()


async def together():
    chart = Chart()
    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(download(name, chart)) for name in SECONDS]
    chart.draw()
    print([task.result() for task in tasks])


print("in turn")
asyncio.run(in_turn())
print("together")
asyncio.run(together())
