"""Runs an asynchronous function as an older page shows it."""

import asyncio


async def brew():
    await asyncio.sleep(0)
    print("tea is ready")


try:
    loop = asyncio.get_event_loop()
    loop.run_until_complete(brew())
except RuntimeError as error:
    print("RuntimeError:", error)
