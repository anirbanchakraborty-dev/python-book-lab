"""Gives up on a download that takes too long."""

import asyncio


async def download(name, seconds):
    try:
        await asyncio.sleep(seconds)
        return f"the {name}"
    except asyncio.CancelledError:
        print(f"  {name} is told to stop")
        raise


async def try_for(limit, name, seconds):
    try:
        async with asyncio.timeout(limit):
            print(await download(name, seconds), "is here")
    except TimeoutError:
        print(f"{name} took longer than {limit} seconds")


async def main():
    await try_for(0.5, "weather", 0.1)
    await try_for(0.5, "song", 2.0)


asyncio.run(main())
