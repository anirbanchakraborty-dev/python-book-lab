"""Shows the downloads in the order in which they finish."""

import asyncio

from waiting import SECONDS


async def download(name):
    await asyncio.sleep(SECONDS[name])
    return f"the {name}"


async def main():
    jobs = [download(name) for name in SECONDS]
    for finished in asyncio.as_completed(jobs):
        print(await finished, "is here")


asyncio.run(main())
