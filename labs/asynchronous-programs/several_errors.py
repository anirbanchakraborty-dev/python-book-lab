"""Two tasks fail at once, and a third is cancelled."""

import asyncio


async def read_price(text):
    return float(text)


async def find_shop(name):
    return {"bakery": "Mill Lane"}[name]


async def slow():
    try:
        await asyncio.sleep(5)
    except asyncio.CancelledError:
        print("the slow task is cancelled")
        raise


async def main():
    async with asyncio.TaskGroup() as group:
        group.create_task(slow())
        group.create_task(read_price("free"))
        group.create_task(find_shop("bank"))


try:
    asyncio.run(main())
except* ValueError as group:
    print("a wrong value:", group.exceptions)
except* KeyError as group:
    print("a missing key:", group.exceptions)
