#!/usr/bin/env python3

"""
    Concurrency Nirvana: Specification
    ==================================

    1. Execution context should not change return type or return value.
    2. All execution contexts should compose.
    3. Any number of tasks should be runnable in any context, regardless of the context stack.
"""

import os
import sys
import time
import gevent
import inspect
import asyncio
import functools
import threading
import concurrent.futures
import multiprocessing as mp

from functools import lru_cache

@lru_cache(maxsize=None)
def getlines(srcfilename):
    return open(srcfilename).read().splitlines()

@lru_cache(maxsize=None)
def getline(srcfilename, srclinenum):
    return getlines(srcfilename)[srclinenum-1]

OUT_DIR = 'TRACE'
os.makedirs(OUT_DIR, exist_ok=True)

pid = os.getpid()

import _thread
current_thread = threading.current_thread
main_thread = threading.main_thread

import collections
lines = collections.defaultdict(list)

def tracer(frame, event, arg=None):

    if sys.is_finalizing():
        sys.settrace(None)
        return None

    ts = time.time()
    P = 'NoParent' if os.getpid() == pid else os.getppid()
    p = os.getpid()
    #t = _thread.get_native_id()
    t = current_thread().native_id
    outfilename = f"{OUT_DIR}/{p}_{t}_{P}.txt"
    srcfilename = frame.f_code.co_filename
    if not os.path.exists(srcfilename):
        return tracer
    srclinenum = frame.f_lineno
    if event == 'line':
        line = getline(srcfilename, srclinenum)
        #with open(outfilename, 'a') as fp:
        #    fp.write(f"{ts}:{srcfilename}:{srclinenum}: {line}\n")
        lines[outfilename].append(f"{ts}:{srcfilename}:{srclinenum}: {line}\n")
    return tracer

def write():
    for outfilename, alllines in lines.items():
        if os.path.exists(outfilename):
            continue
        with open(outfilename, 'a') as fp:
            fp.write(''.join(alllines))

#import atexit
#atexit.register(write)

#sys.settrace(tracer)

### Register At Fork

def after_in_child():
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

#os.register_at_fork(after_in_child=after_in_child)


### Pools

MAX_PROCESSES = os.cpu_count()
MAX_THREADS = os.cpu_count()

def get_processpool(max_workers=MAX_PROCESSES):
    return concurrent.futures.ProcessPoolExecutor(max_workers)

def get_threadpool(max_workers=MAX_THREADS):
    return concurrent.futures.ThreadPoolExecutor(max_workers)

### Context Runners: Single Calls

def run_in_process(func, *args):
    with get_processpool(1) as pool:
        future = pool.submit(func, *args)
        return future.result()

def run_in_thread(func, *args):
    with get_threadpool(1) as pool:
        future = pool.submit(func, *args)
        return future.result()

def run_in_async(func, *args):
    async def corofunc():
        if inspect.iscoroutinefunction(func):
            return await func(*args)
        elif callable(func):
            return func(*args)
        elif inspect.isawaitable(func):
            assert not args
            return await func
        else:
            raise TypeError(type(func))
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(corofunc())
    else:
        # an event loop is running, so escape it
        # by calling ourselves in a subprocess.
        return run_in_process(run_in_async, func, *args)

def run_in_gevent(func, *args):
    return gevent.spawn(func, *args).get()

### Context Runners: Multiple Calls

def multimap(pool, func, args, starmap=False):
    if starmap:
        futures = [pool.submit(func, *arg) for arg in args]
    else:
        futures = [pool.submit(func, arg) for arg in args]
    results = [future.result() for future in futures]
    return results

def multiprocess(func, args, starmap=False):
    with get_processpool() as pool:
        return multimap(pool, func, args, starmap=starmap)

def multithread(func, args, starmap=False):
    with get_threadpool() as pool:
        return multimap(pool, func, args, starmap=starmap)

def multiasync(func, args, starmap=False):
    async def afunc(arg):
        return func(arg)
    async def wrap(coros):
        return asyncio.gather(*coros)
    if starmap:
        coros = [afunc(*arg) for arg in args]
    else:
        coros = [afunc(arg) for arg in args]
    coro = wrap(coros)
    return asyncio.run(coro)

def multigevent(func, args, starmap=False):
    if starmap:
        coros = [gevent.spawn(func, *arg) for arg in args]
    else:
        coros = [gevent.spawn(func, arg) for arg in args]
    gevent.joinall(coros)
    return [coro.get() for coro in coros]

### Examples

def bop(n):
    print('bop', n)
    if n <= 1: return 1
    return n*run4(foo, n-1)

def baz(n):
    print('baz', n)
    if n <= 1: return 1
    return n*run3(bop, n-1)

def bar(n):
    print('bar', n)
    if n <= 1: return 1
    return n*run2(baz, n-1)

def foo(n):
    print('foo', n)
    if n <= 1: return 1
    return n*run1(bar, n-1)

### Example runners

def run0(func, *args):
    return func(*args)

def run1(func, *args):
    return run_in_process(func, *args)

def run2(func, *args):
    return run_in_thread(func, *args)

def run3(func, *args):
    return run_in_async(func, *args)

def run4(func, *args):
    return run_in_gevent(func, *args)


### All Permutations of Contexts with Single Calls

#run0   # works
#run4 = run0    # works
#run3 = run0    # works
#run2 = run0    # works
#run1 = run0    # works
#run1 = run2 = run0    # works
#run1 = run3 = run0    # works
#run1 = run4 = run0    # works
#run2 = run3 = run0    # works
#run2 = run4 = run0    # works
#run3 = run4 = run0    # works
#run1 = run2 = run3 = run0    # works
#run1 = run2 = run4 = run0    # works
#run1 = run3 = run4 = run0    # works
#run2 = run3 = run4 = run0    # works
#run1 = run2 = run3 = run4 = run0 # works

#run1   # works
#run2 = run1    # works
#run3 = run1    # works
#run4 = run1    # works
#run2 = run3 = run1    # works
#run2 = run4 = run1    # works
#run3 = run4 = run1    # works
#run2 = run3 = run4 = run1    # works

#run2   # works
#run1 = run2    # works
#run3 = run2    # works
#run4 = run2    # works
#run1 = run3 = run2    # works
#run1 = run4 = run2    # works
#run3 = run4 = run2    # works
#run1 = run3 = run4 = run2    # works

#run3   # works
#run1 = run3    # works
#run2 = run3    # works
#run4 = run3    # works
#run1 = run2 = run3    # works
#run1 = run4 = run3    # works
#run2 = run4 = run3    # works
#run1 = run2 = run4 = run3    # works

#run4   # works
#run1 = run4    # works
#run2 = run4    # works
#run3 = run4    # works
#run1 = run2 = run4    # works
#run1 = run3 = run4    # works
#run2 = run3 = run4    # works
#run1 = run2 = run3 = run4    # works

if True:
    print("===========")
    foo(16)
    print("===========")
    foo(16)
    print("===========")
    foo(16)
    print("===========")


### Single Contexts with a Single Type of Multi-Call

def square(x):
    return x**2

#multiprocess(square, range(16))
#multithread(square, range(16))
#multiasync(square, range(16))
#multigevent(square, range(16))

### Multiple Contexts with a Single Type of Multi-call

#try:
#    multiprocess(foo, range(16))
#    multithread(foo, range(16))
#except KeyboardInterrupt:
#    print('writing!')
#    write()

#multithread(foo, range(16))
#multithread(foo, range(16))
#multithread(foo, range(16))
multiprocess(foo, range(16))
multiprocess(foo, range(16))
multiprocess(foo, range(16))

#multiasync(foo, range(16))
#multigevent(foo, range(16))

print('done')
#multiprocess(foo, range(16))
#multithread(foo, range(16))
#multiasync(foo, range(16))
#multigevent(foo, range(16))


