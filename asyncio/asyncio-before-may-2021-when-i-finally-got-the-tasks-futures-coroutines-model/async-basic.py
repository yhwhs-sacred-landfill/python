#!/usr/bin/python3

import asyncio
import aiohttp

async def get_ip(client, url):
    while True:
        print('get_ip will now yield')
        async with client.get(url) as response:
            print('get_ip is back')
            assert response.status == 200
            print(await response.read())

async def spin():
    n = 0
    while True:
        print(f"spin: on loop {n}")
        n += 1
        await asyncio.sleep(0.00001)
        #if n == 10000: input()

async def span():
    n = 0
    while True:
        print(f"span: on loop {n}")
        n += 1
        await asyncio.sleep(1.3)

async def spam():
    n = 0
    while True:
        print(f"spam: on loop {n}")
        n += 1
        await asyncio.sleep(0.3)

loop = asyncio.get_event_loop()
client = aiohttp.ClientSession(loop=loop)

asyncio.ensure_future(get_ip(client, 'http://icanhazip.com'))
asyncio.ensure_future(spin())
asyncio.ensure_future(span())
asyncio.ensure_future(spam())
loop.run_forever()
