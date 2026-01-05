#!/usr/bin/python3

import asyncio

async def arange(n):
    for i in range(n):
        yield i

async def main(label):
    async for n in arange(5):
        print(f"{label}: async for: n is {n}")
        await asyncio.sleep(0)

loop = asyncio.get_event_loop()
futures = [main(s) for s in 'abc']
loop.run_until_complete(asyncio.gather(*futures))
loop.close()
