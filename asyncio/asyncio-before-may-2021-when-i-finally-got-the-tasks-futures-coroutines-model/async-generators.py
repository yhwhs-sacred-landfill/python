#!/usr/bin/env python3

import os
import re
import sys
import time

import asyncio
import aiohttp
import aiofiles

async def async_gen():
    base_url = 'http://boards.4chan.org/b'
    qualify_url = lambda n: f"{base_url}/{n}" if n > 1 else base_url
    urls = (qualify_url(n) for n in range(1, 10))
    loop = asyncio.get_event_loop()    
    session = aiohttp.ClientSession(loop = loop)
    for url in urls:
        async with session.get(url) as response:
            yield await response.read()
    await session.close()

async def coro():
    async for x in async_gen():
        print(x)

loop = asyncio.get_event_loop()
loop.run_until_complete(coro())
