#!/usr/bin/env python3

import asyncio
import aiohttp

async def square(n):
    return n**2

async def ident(n):
    return n

async def icanhazip_rever(n):
    async with session.get('http://icanhazip.com') as response:
        content = await response.read()
    page = content.decode().strip('\n')
    return page[::-1]

async def icanhazip_ident(n):
    async with session.get('http://icanhazip.com') as response:
        content = await response.read()
    page = content.decode().strip('\n')
    return page

# asyncio.wait_for(future, timeout = 3)

async def async_gen(N):
    n = 0
    while n < N:
        yield (0, await icanhazip_ident(n))
        yield (1, await icanhazip_rever(n))
        n += 1

async def coro():
    async for parity, value in async_gen(10):
        if parity == 0:
            print(f"ip is {value}")
        elif parity == 1:
            print(f"pi is {value}")

loop = asyncio.get_event_loop()
session = aiohttp.ClientSession(loop = loop)
loop.run_until_complete(coro())
loop.run_until_complete(session.close())

