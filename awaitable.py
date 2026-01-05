#!/usr/bin/python3

import random
import asyncio

class Awaitable:

    def __init__(self):
        pass

    async def __call__(self, n):
        return random.choice([-1, +1]) * n**2

    async def __await__(self, n):
        return self(n).__await__()


class arange:

    def __init__(self, n):
        self.n = n

    async def __aiter__(self):
        for k in range(self.n):
            yield k

awaity = Awaitable()

[await awaity(n) async for n in arange(10)]

