#!/usr/bin/python3

import asyncio

RED    = "\033[01;31m"
GREEN  = "\033[01;32m"
BLUE   = "\033[01;34m"
END    = "\033[00m"

class AsyncGenerator:

    def __init__(self, delay, label, color):
        self.delay = delay
        self.i = 0
        self.label = label
        self.color = color

    def __aiter__(self):
        print(f"In aiter for {self.label}")
        return self

    async def __anext__(self):
        self.i += 1
        await asyncio.sleep(self.delay)
        return self.i


async def async_foreach(t):
    async for x in t:
        print(f'{t.color}{t.label}: now at {x}{END}')


t1 = AsyncGenerator(0.080, 't1', RED)
t2 = AsyncGenerator(0.040, 't2', GREEN)
t3 = AsyncGenerator(0.020, 't3', BLUE)

loop = asyncio.get_event_loop()
asyncio.ensure_future(async_foreach(t1))
asyncio.ensure_future(async_foreach(t2))
asyncio.ensure_future(async_foreach(t3))
loop.run_forever()
