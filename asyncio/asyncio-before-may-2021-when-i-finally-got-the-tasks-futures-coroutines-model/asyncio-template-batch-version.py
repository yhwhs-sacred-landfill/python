#!/usr/bin/env python3

import os
import sys
import json

import asyncio
import aiohttp
import aiofiles


async def fetch(session, url, auth):

    params = {'item': 'something'}

    filename = 'file.txt'

    async with session.get(url, params = params, auth = auth) as response:
        content = await response.read()

    print(content)

    async with aiofiles.open(filename, 'ab') as fp:
        await fp.write(content)
        await fp.flush()


urls = ('http://icanhazip.com' for _ in range(100))

loop = asyncio.get_event_loop()
auth = aiohttp.BasicAuth('username', 'password')
session = aiohttp.ClientSession(loop = loop)

coroutines = (fetch(session, url, auth) for url in urls)
futures = (asyncio.ensure_future(coroutine) for coroutine in coroutines)
loop.run_until_complete(asyncio.gather(*futures))

loop.run_until_complete(session.close())
loop.close()

