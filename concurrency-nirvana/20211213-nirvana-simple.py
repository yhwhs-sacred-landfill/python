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

#mp.set_start_method('spawn', force=True)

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
    return concurrent.futures.ProcessPoolExecutor(max_processes)

def get_threadpool(max_threads):
    # THIS fucking fixes it. Why?
    if in_main_process() and in_main_thread():
        #return concurrent.futures.ThreadPoolExecutor(1)
        if max_threads > 1:
            print(f"Hit the tricky path!")
            log()
        return concurrent.futures.ThreadPoolExecutor(max_threads)
    else:
        return concurrent.futures.ThreadPoolExecutor(max_threads)

def _run(n, func, *args, **kwds):
    return (n, func(*args, **kwds))

def _gather(futures):
    results = {}
    for future in concurrent.futures.as_completed(futures):
        n, results[n] = future.result()
    return [v for k,v in sorted(results.items())]

def multiprocess(func, args, starmap=False):
    with get_processpool(MAX_PROCESSES) as pool:
        if starmap: futures = [pool.submit(_run, n, func, *arg) for n, arg in enumerate(args)]
        else:       futures = [pool.submit(_run, n, func, arg) for n, arg in enumerate(args)]
    return _gather(futures)

def multithread(func, args, starmap=False):
    with get_threadpool(MAX_THREADS) as pool:
        if starmap: futures = [pool.submit(_run, n, func, *arg) for n, arg in enumerate(args)]
        else:       futures = [pool.submit(_run, n, func, arg) for n, arg in enumerate(args)]
    return _gather(futures)

def filter_dirs(path):
    if os.path.isdir(path):
        return path
    else:
        return None

def filter_files(path):
    if os.path.isfile(path):
        return path
    else:
        return None

def get_dirs(dirname):
    listdir = os.listdir(dirname)
    paths = [os.path.join(dirname, d) for d in listdir]
    isdirs = list(filter(bool, multithread(filter_dirs, paths)))
    return isdirs

def get_files(dirname):
    listdir = os.listdir(dirname)
    paths = [os.path.join(dirname, d) for d in listdir]
    isfiles = list(filter(bool, multiprocess(filter_files, paths)))
    return isfiles

def call(f, *args):
    return f(*args)

from functools import reduce
from operator import add

def fuzz():
    time.sleep(FUZZ_SCALE*random.random())

def walk1(dirname):
    runner1 = multiprocess
    runner2 = multithread
    fuzz()
    dirs, fils = runner1(call, [(get_dirs, dirname), (get_files, dirname)], starmap=True)
    fuzz()
    subfileses = runner2(walk2, dirs)
    fuzz()
    subfiles = reduce(add, subfileses, [])
    return fils + subfiles

def walk2(dirname):
    runner1 = multithread
    runner2 = multiprocess
    fuzz()
    dirs, fils = runner1(call, [(get_dirs, dirname), (get_files, dirname)], starmap=True)
    fuzz()
    subfileses = runner2(walk1, dirs)
    fuzz()
    subfiles = reduce(add, subfileses, [])
    return fils + subfiles

### Single Contexts with a Single Type of Multi-Call

FUZZ_SCALE = 0.0001
if __name__ == '__main__':
    MAX_PROCESSES = 5
    MAX_THREADS = 5
    results = walk1('cake/a/a')
    results = walk2('cake/a/a')
    results = walk1('cake/a/a')
    results = walk2('cake/a/a')

    print(results)
    print('done')
