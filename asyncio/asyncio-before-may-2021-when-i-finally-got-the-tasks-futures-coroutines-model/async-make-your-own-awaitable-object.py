#!/usr/bin/python3

from types import coroutine
import asyncio

class awaitable:

    def __init__(self, name, value):
        self.name = name
        self.value = value

    def __await__(self):
        self.value += 1
        yield f"{self.name}: {self.value}"


async def main(label):
    a = awaitable(f'{label}-a', 1000)
    b = awaitable(f'{label}-b', 2000)
    c = awaitable(f'{label}-c', 3000)
    while True:
        await a
        await b
        await c
    print('main is done')


coro1 = main('1')
coro2 = main('2')
coros = [coro1, coro2]
while True:
    for coro in coros:
        try:
            val = coro.send(None)
            print(f"coro.send(None) returned {val}")
        except Exception as e:
            print(e)
            raise e
