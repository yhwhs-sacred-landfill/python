#!/usr/bin/python3

import asyncio

async def spin():
    n = 0
    while True:
        print(f"spin: on loop {n}")
        n += 1
        await asyncio.sleep(0.1)

async def span():
    n = 0
    while True:
        print(f"span: on loop {n}")
        n += 1
        await asyncio.sleep(1.3)

async def spam():
    n = 0
    while True:
        print(f"spam: on loop {n}")
        n += 1
        await asyncio.sleep(0.3)

loop = asyncio.get_event_loop()

#asyncio.tasks.Task(spin(), loop = loop)
#asyncio.tasks.Task(span(), loop = loop)
#asyncio.tasks.Task(spam(), loop = loop)

asyncio.tasks.Task(spin())
asyncio.tasks.Task(span())
asyncio.tasks.Task(spam())

loop.run_forever()
