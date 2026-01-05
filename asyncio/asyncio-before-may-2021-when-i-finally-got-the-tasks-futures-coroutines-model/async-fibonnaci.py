#!/usr/bin/python3

import time
import asyncio

loop = asyncio.get_event_loop()

async def slow_fib(n):
    #print(f"Entering coroutine slow_fib({n})")
    if n in (0, 1):
        result = n
    else:
        result = await slow_fib(n-1) + await slow_fib(n-2)
    return result

result = loop.run_until_complete(slow_fib(35))
print(result)
loop.close()
