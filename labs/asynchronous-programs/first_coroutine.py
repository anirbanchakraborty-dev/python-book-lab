"""Two coroutines, and the order in which their lines run."""

import asyncio


async def boil(name, seconds):
    print(f"{name}: on the stove")
    await asyncio.sleep(seconds)
    print(f"{name}: ready")
    return f"hot {name}"


async def main():
    print("one after the other")
    print(await boil("water", 0.4))
    print(await boil("milk", 0.1))
    print("together")
    async with asyncio.TaskGroup() as group:
        water = group.create_task(boil("water", 0.4))
        milk = group.create_task(boil("milk", 0.1))
    print(water.result(), "and", milk.result())


asyncio.run(main())
