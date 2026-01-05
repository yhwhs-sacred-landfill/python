#!/usr/bin/python3

import asyncio

async def arange(n):
    for i in range(n):
        await asyncio.sleep(0)
        yield i

async def main(label):
    async for n in arange(10):
        print(f"{label}: async for: n is {n}")

loop = asyncio.get_event_loop()
futures = [main(s) for s in 'abc']
loop.run_until_complete(asyncio.gather(*futures))
loop.close()
