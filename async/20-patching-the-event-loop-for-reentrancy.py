#!/usr/bin/env python3

import time
import asyncio

def _patch_loop(loop):
    loop._check_running = (lambda self: None).__get__(loop)

def run_until_complete(coro):
    loop = asyncio.get_event_loop()
    if loop.is_running():
        old = loop
        new = asyncio.new_event_loop()
        _patch_loop(new)
        asyncio.set_event_loop(new)
        result = new.run_until_complete(coro)
        asyncio.set_event_loop(old)
        new.stop()
        new.close()
        return result
    else:
        return loop.run_until_complete(coro)

async def coroutine(n):
    print(f"coroutine: n is {n}")
    return n*function(n-1)

def function(n):
    print(f"function: n is {n}")
    if n <= 1:
        return 1
    else:
        return n*run_until_complete(coroutine(n-1))

def main():
    return function(10)
