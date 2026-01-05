#!/usr/bin/python3

import random
import asyncio

RED    = "\033[01;31m"
GREEN  = "\033[01;32m"
BLUE   = "\033[01;34m"
END    = "\033[00m"

class AsyncContextManager:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    async def __aenter__(self):
        print(f'{self.color}{self.name}: entering context{END}')
        await asyncio.sleep(0.02 * random.random())

    async def __aexit__(self, exc_type, exc, tb):
        print(f'{self.color}{self.name}: exiting context{END}')
        await asyncio.sleep(0.02 * random.random())

async def async_with(name, color):

    while True:

        async with AsyncContextManager(name, color) as c:

            print(f"{color}{name}: omgwtfasyncwith{END}")

            await asyncio.sleep(0.02 * random.random())

loop = asyncio.get_event_loop()
future1 = asyncio.ensure_future(async_with('w1', RED))
future2 = asyncio.ensure_future(async_with('w2', GREEN))
future3 = asyncio.ensure_future(async_with('w3', BLUE))
loop.run_forever()
# loop.run_until_complete(future)
