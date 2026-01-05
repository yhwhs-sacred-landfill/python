#!/usr/bin/env python3

import os
import time
import atexit
import signal
import threading
import concurrent.futures
import multiprocessing as mp

MAX_THREADS = 64
MAX_PROCESSES = 8
threadpool  = concurrent.futures.ThreadPoolExecutor(MAX_THREADS)
processpool = concurrent.futures.ProcessPoolExecutor(MAX_PROCESSES)

def shutdown_pools_at_exit():
    try:
        print('shutdown: starting')
        for process in mp.active_children():
            os.kill(process.pid, signal.SIGKILL)
        processpool.shutdown(wait=False, cancel_futures=True)
        threadpool.shutdown(wait=False, cancel_futures=True)
        print('shutdown: finished')
    except:
        pass

#atexit.register(shutdown_pools_at_exit)

####

def foo():
    print('foo: starting')
    return 42

def bar():
    print('bar: starting')
    1/0

def bad():
    print('bad: starting')
    time.sleep(100000)

pool = processpool
future1 = pool.submit(foo)
future2 = pool.submit(bar)
future3 = pool.submit(bad)


print('all done')

# This hangs whenever we try to close the interpreter,
# whether or not we schedule the shutdown function at exit time.


