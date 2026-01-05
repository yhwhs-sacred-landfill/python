#!/usr/bin/env python3

import os
import types
import atexit
import inspect
import asyncio
import aiohttp
import aiofiles
import concurrent.futures
import multiprocessing as mp

max_threads = 64
max_processes = os.cpu_count()
timeout = 600

async def get_session():
    """ aiohttp complains if this isn't created in an async function,
        but the function doesn't need to be awaited. """
    return aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(timeout))

def shutdown():
    loop.run_until_complete(session.close())
    loop.close()

threadpool = concurrent.futures.ThreadPoolExecutor(max_threads)
processpool = concurrent.futures.ProcessPoolExecutor(max_processes)
loop = asyncio.get_event_loop()
session = loop.run_until_complete(get_session())
atexit.register(shutdown)

async def get(url):
    """ HTTP GET request. """
    async with session.get(url) as response:
        return await response.read()

def run_coroutine_function(func, *args, **kwds):
    coro = func(*args, **kwds)
    return loop.run_until_complete(coro)

def run_coroutine(coro, *args, **kwds):
    if args or kwds:
        raise ValueError(f"Cannot run instantiated coroutine with nonempty arguments.")
    return loop.run_until_complete(coro)

def run_function(func, *args, **kwds):
    return func(*args, **kwds)

def run(func, *args, **kwds):
    if inspect.iscoroutinefunction(func):
        return run_coroutine_function(func, *args, **kwds)
    elif inspect.iscoroutine(func):
        return run_coroutine(func, *args, **kwds)
    elif isinstance(func, types.FunctionType):
        return func(*args, **kwds)
    else:
        raise TypeError(type(func))

def run_in_process(func, *args, **kwds):
    if inspect.iscoroutinefunction(func):
        coro = corofunc(*args, **kwds)
        return loop.run_until_complete(coro)
    elif inspect.iscoroutine(func):
        if args or kwds:
            raise ValueError(f"Cannot run instantiated coroutine with nonempty arguments.")
        return loop.run_until_complete(func)
    elif callable(func):
        return func(*args, **kwds)
    else:
        raise TypeError(type(func))
    if inspect.iscoroutine()
    return processpool.submit(func, *args, **kwds)

def run_in_thread(func, *args, **kwds):
    if isinstance():
    return threadpool.submit(func, *args, **kwds)

def to_coroutine(func, *args, **kwds):
    async def afunc(*args, **kwds):
        return await asyncio.to_thread(func, *args, **kwds)
    return afunc(*args, **kwds)

def to_function(coro, *args, **kwds):
    if inspect.iscoroutine(coro):
        if args or kwds:
            raise ValueError(f"Cannot accept instantiated coroutine with nonempty arguments.")
        def func():
            return loop.run_until_complete(coro, *args, **kwds)
    elif inspect.iscoroutinefunction(coro):
        def func(*args, **kwds):
            return loop.run_until_complete(coro(*args, **kwds))
    else:
        raise TypeError(type(coro))
    return func

async def afoo(x):
    return x**2

print(run(get('http://icanhazip.com')).decode().strip())

print(to_function(afoo(1))())
print(to_function(afoo)(2))
print(to_thread(afoo)(3))
