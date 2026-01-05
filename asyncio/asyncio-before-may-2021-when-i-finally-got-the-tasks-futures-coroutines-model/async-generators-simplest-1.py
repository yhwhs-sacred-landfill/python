#!/usr/bin/python3

import asyncio

async def arange(n):
    for i in range(n):
        yield i

async def main():
    async for n in arange(10):
        print(f"async for: n is {n}")

loop = asyncio.get_event_loop()
loop.run_until_complete(main())
loop.close()
