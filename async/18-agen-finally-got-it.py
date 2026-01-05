#!/usr/bin/env python3

import os
import sys
import random
import asyncio

async def agen(n):
    """Yield numbers from 0 to `to` every `delay` seconds."""
    for k in range(n):
        yield k
        t = random.uniform(0, 1)
        await asyncio.sleep(t)

async def worker(n):
    s = 0
    async for k in agen(10):
        print(f"worker {n} got {k} from agen")
        s += k
    return s

async def main():
    tasks = []
    for n in range(10):
        task = asyncio.create_task(worker(n))
        tasks.append(task)

    await asyncio.sleep(0)
    print(f"main doing work")
    await asyncio.sleep(1.5)
    print(f"main done with its work, waiting on background tasks")
    await asyncio.wait(tasks, timeout=1)

asyncio.run(main())
