#!/usr/bin/env python3

"""
    Concurrency Nirvana: Specification
    ==================================

    1. Execution context should not change return type or return value.
    2. All execution contexts should compose.
    3. Any number of tasks should be runnable in any context, regardless of the context stack.

    This is accomplished by a requirement of limiting
    the number of threads in threadpools within the
    main process and main thread.
"""

import os
import sys
import time
import gevent
import pickle
import signal
import inspect
import _thread
import asyncio
import functools
import threading
import traceback
import concurrent.futures
import multiprocessing as mp

### Contexts

def in_main_process():
    return mp.current_process().name == 'MainProcess'

def in_main_thread():
    return threading.current_thread().name == 'MainThread'

def get_context():
    return (mp.current_process(), threading.current_thread())

def get_context_name():
    return tuple(t.name for t in get_context())

def log():
    print(*get_context_name(), threading.enumerate())

### Pools

def get_processpool(max_processes):
    log()
    return concurrent.futures.ProcessPoolExecutor(max_processes)

def get_threadpool(max_threads):
    # THIS fucking fixes it. Why?
    log()
    if in_main_process() and in_main_thread():
        #return concurrent.futures.ThreadPoolExecutor(1)
        if max_threads > 1:
            print(f"Hit the tricky path!")
        return concurrent.futures.ThreadPoolExecutor(max_threads)
    else:
        return concurrent.futures.ThreadPoolExecutor(max_threads)


### Context Runners: Single Calls

def run_in_process(func, *args):
    with get_processpool(1) as pool:
        future = pool.submit(func, *args)
    return future.result()

def run_in_thread(func, *args):
    with get_threadpool(1) as pool:
        future = pool.submit(func, *args)
    return future.result()


### Context Runners: Multiple Calls

def multiprocess(func, args):
    with get_processpool(MAX_PROCESSES) as pool:
        futures = [pool.submit(func, arg) for arg in args]
    return [future.result() for future in futures]

def multithread(func, args, starmap=False):
    with get_threadpool(MAX_THREADS) as pool:
        futures = [pool.submit(func, arg) for arg in args]
        x = 1
    return [future.result() for future in futures]


### Examples

def square(n):
    return n**2

def low():
    with get_processpool(8) as pool:
        pool.map(square, range(4))
    with get_threadpool(8) as pool:
        pool.map(square, range(4))

def bop(n):
    print('bop', n)
    if n <= 1: return 1
    low()
    return n*run2(foo, n-1)

def baz(n):
    print('baz', n)
    if n <= 1: return 1
    return n*run1(bop, n-1)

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


### Single Contexts with a Single Type of Multi-Call

if __name__ == '__main__':
    MAX_PROCESSES = 8
    MAX_THREADS = 8
    N = 10
    multiprocess(foo, range(N))
    multithread(foo, range(N))
    multiprocess(foo, range(N))
    multithread(foo, range(N))
    multiprocess(foo, range(N))
    multithread(foo, range(N))

    print('done')
