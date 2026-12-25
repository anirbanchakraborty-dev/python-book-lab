"""Passes work from one coroutine to two others through a queue."""

import asyncio


async def take_orders(queue):
    for dish in ["soup", "rice", "fish", "cake", "tea"]:
        await queue.put(dish)
    for _ in range(2):
        await queue.put(None)  # one for each cook


async def cook(name, seconds, queue):
    dishes = []
    while (dish := await queue.get()) is not None:
        await asyncio.sleep(seconds)
        dishes.append(dish)
    print(name, "cooked", dishes)


async def main():
    queue = asyncio.Queue(maxsize=2)
    async with asyncio.TaskGroup() as group:
        group.create_task(take_orders(queue))
        group.create_task(cook("Anna", 0.2, queue))
        group.create_task(cook("Omar", 0.5, queue))


asyncio.run(main())
