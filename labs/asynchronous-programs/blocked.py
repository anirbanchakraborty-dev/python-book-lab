"""Sleeps with time.sleep inside a coroutine, and so stops them all."""

import asyncio
import time

from waiting import SECONDS, Chart


async def download(name, chart):
    chart.begin(name)
    time.sleep(SECONDS[name])
    chart.end(name)


async def main():
    chart = Chart()
    async with asyncio.TaskGroup() as group:
        for name in SECONDS:
            group.create_task(download(name, chart))
    chart.draw()


asyncio.run(main())
