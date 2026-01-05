#!/usr/bin/env python3

import os
import time
import functools
import contextvars

import asyncio
import threading
import concurrent.futures
import multiprocessing as mp

MAX_THREADS = 64
MAX_PROCESSES = 2*os.cpu_count()

processpool = concurrent.futures.ProcessPoolExecutor(MAX_PROCESSES)
threadpool = concurrent.futures.ThreadPoolExecutor(MAX_THREADS)
loop = asyncio.get_event_loop()


async def to_thread(func, /, *args, **kwargs):
    loop = asyncio.get_running_loop()
    ctx = contextvars.copy_context()
    func_call = functools.partial(ctx.run, func, *args, **kwargs)
    return await loop.run_in_executor(threadpool, func_call)


async def to_process(func, /, *args, **kwargs):
    loop = asyncio.get_running_loop()
    func_call = functools.partial(func, *args, **kwargs)
    return await loop.run_in_executor(processpool, func_call)


async def to_shell(cmd):
    proc = await asyncio.create_subprocess_shell(
        cmd,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    stdout, stderr = await proc.communicate()
    return proc.returncode

def sync(n):
    print(f"sync: called with arg {n}")
    return n


async def main():

    if False:
        from bound import cpu_bound, io_bound
        jobs = (to_process(cpu_bound) for n in range(os.cpu_count()))
        coros1 = asyncio.gather(*jobs)

        jobs = (to_thread(io_bound) for n in range(os.cpu_count()))
        coros2 = asyncio.gather(*jobs)

        results = await asyncio.gather(coros1, coros2)
        return results

    return await to_shell("cowsay boop")

if __name__ == '__main__':
    result = loop.run_until_complete(main())
    print(result)

