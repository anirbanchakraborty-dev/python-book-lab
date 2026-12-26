"""Calls a coroutine function and forgets the await."""

import asyncio


async def boil():
    print("on the stove")
    await asyncio.sleep(0.1)


async def main():
    boil()
    print("the kitchen closes")


asyncio.run(main())
