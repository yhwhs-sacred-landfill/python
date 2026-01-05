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
import random
import inspect
import _thread
import asyncio
import functools
import threading
import traceback
import concurrent.futures
import multiprocessing as mp


### Contexts
PID = os.getpid()

def in_main_process():
    return mp.current_process().name == 'MainProcess'
    #return PID == os.getpgid(os.getpid())

def in_main_thread():
    return threading.current_thread().name == 'MainThread'

def in_main_context():
    return in_main_process() and in_main_thread()

def context():
    if in_main_process() and in_main_thread():
        return 'PT'
    if in_main_process() and not in_main_thread():
        return 'Pt'
    if not in_main_process() and in_main_thread():
        return 'pT'
    if not in_main_process() and not in_main_thread():
        return 'pt'
    raise RuntimeError("What?")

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
    return concurrent.futures.ThreadPoolExecutor(max_threads)


### Context Runners: Multiple Calls

def multiprocess(func, args, starmap=False, return_futures=False):
    if not starmap: args = [(arg,) for arg in args]
    with get_processpool(MAX_PROCESSES) as pool:
        futures = [pool.submit(func, *arg) for arg in args]
        return [future if return_futures else future.result() for future in futures]


def multithread(func, args, starmap=False, return_futures=False):
    if not starmap: args = [(arg,) for arg in args]
    with get_threadpool(MAX_THREADS) as pool:
        futures = [pool.submit(func, *arg) for arg in args]
        return [future if return_futures else future.result() for future in futures]


### Context Runners: Single Calls

def run_in_process(func, *args, return_futures=False):
    [result] = multiprocess(func, [args], starmap=True, return_futures=return_futures)
    return result

def run_in_thread(func, *args, return_futures=False):
    [result] = multithread(func, [args], starmap=True, return_futures=return_futures)
    return result

#if n > 2: run_in_process(justthread, 2)
#if n > 2: run_in_process(justprocess, 2)

### Examples

def fuzz():
    time.sleep(FUZZ_SCALE*random.random())

def square(n):
    context()
    return n**2

def justthread(n):
    fuzz()
    return run_in_thread(square, n)

def justprocess(n):
    fuzz()
    print(context())
    return run_in_process(square, n)

def threads_in_threads():
    with get_threadpool(2):
        return [*pool.map(justthread, [4, 4])]

def threads(n):
    fuzz()
    with get_threadpool(8) as pool:
        results = list(pool.map(square, range(4)))
    fuzz()
    print(results)
    if thread_ok():
        multiprocess(justprocess, [n, n])
        multiprocess(justthread, [n, n])
        multithread(justprocess, [n, n])
        multithread(justthread, [n, n])
    return results

def processes(n):
    fuzz()
    with get_processpool(8) as pool:
        results = list(pool.map(square, range(4)))
    fuzz()
    print(results)
    if process_ok():
        multiprocess(justprocess, [n, n])
        multiprocess(justthread, [n, n])
        multithread(justprocess, [n, n])
        multithread(justthread, [n, n])
    return results


def process_ok():
    return in_main_process() and in_main_thread()

def thread_ok():
    return in_main_thread()

FUZZ_SCALE = 0.001

if __name__ == '__main__':
    MAX_PROCESSES = 8
    MAX_THREADS = 8
    N = 10
    threads(N)
    processes(N)
    multiprocess(threads, range(N))
    multithread(threads, range(N))
    multiprocess(processes, range(N))
    multithread(processes, range(N))
    threads(N)
    processes(N)
    multiprocess(threads, range(N))
    multithread(threads, range(N))
    multiprocess(processes, range(N))
    multithread(processes, range(N))

    print('done')

