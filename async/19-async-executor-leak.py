#!/usr/bin/env python3

import os
import asyncio
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures import ThreadPoolExecutor

_pools = {}

def get_processpool():
    try:
        return _pools['process']
    except KeyError:
        pool = _pools['process'] = ProcessPoolExecutor(os.cpu_count())
        return pool

def get_threadpool():
    try:
        return _pools['thread']
    except KeyError:
        pool = _pools['thread'] = ThreadPoolExecutor(8*os.cpu_count())
        return pool

def leaker():
    x = list(range(int(1000)))


async def function():
    loop = asyncio.get_running_loop()
    for i in range(10000):
        await loop.run_in_executor(get_processpool(), leaker)
        print(f"Round {i}")

while True:
    loop = asyncio.get_event_loop()
    result = loop.run_until_complete(function())
    # at this point, `ps -o rss -p {pid}` outputs about 10MB
    pid = os.getpid()
    print(f"pid is:", pid)
    print(os.popen(f"ps -o rss -p {pid}").read())
    input()
