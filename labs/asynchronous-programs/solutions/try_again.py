"""Asks a slow server up to three times, with a limit for each try."""

import asyncio

answers = iter([1.5, 1.5, 0.1])  # the seconds that each try would take


async def ask():
    await asyncio.sleep(next(answers))
    return "18 degrees"


async def ask_again(tries, limit):
    for attempt in range(1, tries + 1):
        try:
            async with asyncio.timeout(limit):
                return await ask()
        except TimeoutError:
            print(f"try {attempt} took too long")
    return None


print(asyncio.run(ask_again(tries=3, limit=0.5)))
