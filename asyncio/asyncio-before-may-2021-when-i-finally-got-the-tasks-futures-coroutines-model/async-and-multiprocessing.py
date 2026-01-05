#!/usr/bin/python3

import random
import asyncio
import multiprocessing as mp

async def compute(x,y):
    #print(f"Calling compute({x}, {y})")
    await asyncio.sleep(1)
    result = x+y
    #print(f"Finished compute({x}, {y})")
    return result

async def print_sum(x,y):
    #print(f"Calling print_sum()")
    result = await compute(x,y)
    #print(f"Finished print_sum()")
    return result

def do_async_job(i):
    print(f"Starting job {i}")
    rand = lambda: (random.randint(0,1e8), random.randint(0,1e8))

    loop = asyncio.get_event_loop()
    loop.run_until_complete(asyncio.gather(
        *[print_sum(*rand()) for _ in range(10000)]
    ))
    loop.close()
    print(f"Finished job {i}")

pool = mp.Pool(2 * mp.cpu_count())
pool.map(do_async_job, range(2 * mp.cpu_count()))
pool.close()
