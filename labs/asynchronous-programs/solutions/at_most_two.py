"""Runs the five downloads, but at most two at a time."""

import asyncio

from waiting import SECONDS, Chart


async def download(name, chart, places):
    async with places:
        chart.begin(name)
        await asyncio.sleep(SECONDS[name])
        chart.end(name)


async def main():
    chart = Chart()
    places = asyncio.Semaphore(2)
    async with asyncio.TaskGroup() as group:
        for name in SECONDS:
            group.create_task(download(name, chart, places))
    chart.draw()


asyncio.run(main())
