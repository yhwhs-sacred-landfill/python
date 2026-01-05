#!/usr/bin/env python3

import asyncio

async def coro():
    print("coro is executing")
    await asyncio.sleep(1)
    return 42

async def main():
    # this schedules task to run soon.
    task = asyncio.create_task(coro())

    # however, in cooperative multitasking, we get to
    # decide when we yield control to the kernel,
    # so it won't run until we either:

    # 1. run it explicitly, or
    # 2. await a future-like object that spins the event loop.

    # Here's an example of an operation that spins the loop.

    print(f"before 0 second sleep")
    await asyncio.sleep(0)
    print(f"after 0 second sleep")

    # now this will wait until task is complete
    result = await task
    return result

result = asyncio.run(main())
print(result)
