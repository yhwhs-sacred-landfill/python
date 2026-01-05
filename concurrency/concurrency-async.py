#!/usr/bin/env python3

import time
import requests

import asyncio
import aiohttp

async def fetch_webpage(url, label = ""):

    for n in range(3):

        print(f"coroutine {label} interation {n}: before async with")

        async with session.get(url) as response:

            print(f"coroutine {label} interation {n}: before await")

            content = await response.read()

            print(f"coroutine {label} interation {n}: after await")

        print(f"coroutine {label} interation {n}: after async with")

    return content


before = time.time()

loop = asyncio.get_event_loop()

session = aiohttp.ClientSession(loop = loop)

urls = ["http://icanhazip.com" for _ in range(100)]

coroutines = [fetch_webpage(url, label = n) for n, url in enumerate(urls)]

loop.run_until_complete(asyncio.gather(*coroutines))

loop.run_until_complete(session.close())

after = time.time()

print(f"{after - before}")
