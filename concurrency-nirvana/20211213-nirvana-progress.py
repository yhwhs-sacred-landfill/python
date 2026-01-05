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
import pickle
import signal
import pebble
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

def is_interactive():
    return hasattr(sys, 'ps2')

### Pools

def get_processpool(max_processes):
    return concurrent.futures.ProcessPoolExecutor(max_processes)

def get_threadpool(max_threads):
    # THIS fucking fixes it. Why?
    if in_main_process() and in_main_thread() and max_threads > 1:
        # return concurrent.futures.ThreadPoolExecutor(1)
        print('Hit tricky path')
    return concurrent.futures.ThreadPoolExecutor(max_threads)


### Context Runners: Multiple Calls

def multiprocess(func, args, starmap=False):
    with get_processpool(MAX_PROCESSES) as pool:
        if starmap: futures = [pool.submit(func, *arg) for n, arg in enumerate(args)]
        else:       futures = [pool.submit(func, arg) for n, arg in enumerate(args)]
        return [future.result() for future in futures]


def multithread(func, args, starmap=False):
    with get_threadpool(MAX_THREADS) as pool:
        if starmap: futures = [pool.submit(func, *arg) for n, arg in enumerate(args)]
        else:       futures = [pool.submit(func, arg) for n, arg in enumerate(args)]
        return [future.result() for future in futures]


### Context Runners: Single Calls

def run_in_process(func, *args):
    return multiprocess(func, [args], starmap=True)

def run_in_thread(func, *args):
    return multithread(func, [args], starmap=True)


### Examples

def square(n):
    return n**2

def justthread(n):
    with get_threadpool(8) as pool:
        results = list(pool.map(square, range(4)))
    print(results)
    return results

def justprocess(n):
    with get_processpool(8) as pool:
        results = list(pool.map(square, range(4)))
    print(results)
    return results

if __name__ == '__main__':
    MAX_PROCESSES = 8
    MAX_THREADS = 8
    N = 10
    multiprocess(justthread, range(N))
    multithread(justprocess, range(N))
    multiprocess(justthread, range(N))
    multithread(justprocess, range(N))
    multiprocess(justthread, range(N))
    multithread(justprocess, range(N))
    multiprocess(justthread, range(N))
    multithread(justprocess, range(N))

    print('done')
