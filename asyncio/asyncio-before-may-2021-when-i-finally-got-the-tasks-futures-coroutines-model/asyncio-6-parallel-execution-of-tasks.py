#!/usr/bin/python3

import asyncio
import random

RANDOM = True
SLEEP_TIME = lambda: random.random() if RANDOM else 1

async def factorial(name, number):
    N = 1
    for n in range(1, number + 1):
        print("Task %s: Compute factorial(%s)..." % (name, n))
        await asyncio.sleep(SLEEP_TIME())
        N *= n
    print("Task %s: factorial(%s) = %s" % (name, number, N))

loop = asyncio.get_event_loop()

loop.run_until_complete(
    asyncio.gather(
        factorial("A", 4),
        factorial("B", 5),
        factorial("C", 6),
    )
)

loop.close()
