"""Gives a function that blocks to a thread, and awaits the thread."""

import asyncio
import time

from waiting import SECONDS, Chart


def old_download(name):
    """Stand in for a library that knows nothing of asyncio."""
    time.sleep(SECONDS[name])


async def download(name, chart):
    chart.begin(name)
    await asyncio.to_thread(old_download, name)
    chart.end(name)


async def main():
    chart = Chart()
    async with asyncio.TaskGroup() as group:
        for name in SECONDS:
            group.create_task(download(name, chart))
    chart.draw()


asyncio.run(main())
