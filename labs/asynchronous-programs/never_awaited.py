"""Calls a coroutine function and forgets the await."""

import asyncio


async def boil():
    print("on the stove")
    await asyncio.sleep(0.1)


async def main():
    result = boil()
    print("the call gave a", type(result).__name__)


asyncio.run(main())
