"""Runs an asynchronous function with asyncio.run()."""

import asyncio


async def brew():
    await asyncio.sleep(0)
    print("tea is ready")


asyncio.run(brew())
