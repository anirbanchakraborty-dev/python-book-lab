"""Cancels a slow job, which still tidies up."""

import asyncio


async def copy_photos():
    copied = 0
    try:
        while True:
            await asyncio.sleep(0.3)
            copied += 1
            print("photo", copied)
    finally:
        print("tidied up after", copied, "photos")


async def main():
    job = asyncio.create_task(copy_photos())
    await asyncio.sleep(1.05)
    job.cancel()
    try:
        await job
    except asyncio.CancelledError:
        print("the job was cancelled:", job.cancelled())


asyncio.run(main())
