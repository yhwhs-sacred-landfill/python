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
import traceback

def printer(signum, frame):
    ts = threads = threading.enumerate()
    ps = processes = mp.active_children()
    print(f"current process:", mp.current_process())
    print(f"current thread:", threading.current_thread())
    print(f"have {len(threads)} threads")
    print(f"have {len(processes)} processes")
    traceback.print_stack(frame)

def handler(signum, frame):
    ts = threads = threading.enumerate()
    ps = processes = mp.active_children()
    print(f"current process:", mp.current_process())
    print(f"current thread:", threading.current_thread())
    print(f"have {len(threads)} threads")
    print(f"have {len(processes)} processes")
    traceback.print_stack(frame)

    t = threads[2]
    p = processes[0]
    #__import__('IPython').embed()
    breakpoint()


def register_signal_handlers():
    import signal
    signal.signal(signal.SIGUSR1, printer)
    signal.signal(signal.SIGUSR2, handler)

import signal
#signal.signal(signal.SIGINT, handler)
signal.signal(signal.SIGUSR1, printer)
signal.signal(signal.SIGUSR2, handler)
os.register_at_fork(after_in_child=register_signal_handlers)

import concurrent.futures
import multiprocessing as mp

### Register At Fork

def after_in_child():
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

#os.register_at_fork(after_in_child=after_in_child)


### Pools

class ProcessPoolExecutor(concurrent.futures.ProcessPoolExecutor):
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.shutdown(wait=True)
        return False

class ThreadPoolExecutor(concurrent.futures.ThreadPoolExecutor):
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.shutdown(wait=True)
        return False

def get_processpool(n=None):
    return concurrent.futures.ProcessPoolExecutor(n or MAX_PROCESSES)

def get_threadpool(n=None):
    return concurrent.futures.ThreadPoolExecutor(n or MAX_THREADS)

### Context Runners: Single Calls

def run_in_process(func, *args):
    #print(" ( run_in_process:", mp.current_process(), threading.current_thread())
    with get_processpool(1) as pool:
        future = pool.submit(func, *args)
    #print('  * run_in_process with ended')
    r = future.result()
    #print(' ) run_in_process got result')
    return r

def run_in_thread(func, *args):
    #print(" ( run_in_thread:", mp.current_process(), threading.current_thread())
    with get_threadpool(1) as pool:
        future = pool.submit(func, *args)
    #print('  * run_in_thread with ended')
    r = future.result()
    #print(' ) run_in_thread got result')
    return r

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

def futuremap(pool, func, args, starmap=False):
    if starmap:
        futures = [pool.submit(func, *arg) for arg in args]
    else:
        futures = [pool.submit(func, arg) for arg in args]
    return futures

def multiprocess(func, args, starmap=False):
    print("(( multiprocess:", mp.current_process(), threading.current_thread())
    with get_processpool() as pool:    
        futures = futuremap(pool, func, args, starmap=starmap)
    #print('  * multiprocess with ended')
    rs = [future.result() for future in futures]
    print(')) multiprocess got result')
    return rs

def multithread(func, args, starmap=False):
    print("(( multithread:", mp.current_process(), threading.current_thread())
    with get_threadpool() as pool:
        futures = futuremap(pool, func, args, starmap=starmap)
    #print('  * multithread with ended')
    rs = [future.result() for future in futures]
    print(')) multithread got result')
    return rs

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


#print("===========")
#foo(16)
#print("===========")
#foo(16)
#print("===========")
#foo(16)
#print("===========")


### Single Contexts with a Single Type of Multi-Call

N = 4
MAX_PROCESSES = N
MAX_THREADS = N
multiprocess(foo, range(N))
multithread(foo, range(N))
multiprocess(foo, range(N))
multithread(foo, range(N))
multiprocess(foo, range(N))
multithread(foo, range(N))

print('done')
