#!/usr/bin/env python3

import os
import time
import atexit
import signal
import pebble
import threading
import concurrent.futures
import multiprocessing as mp

MAX_THREADS = 64
MAX_PROCESSES = 8
threadpool  = pebble.ThreadPool(MAX_THREADS)
processpool = pebble.ProcessPool(MAX_PROCESSES)

def shutdown_pools_at_exit():
    print('shutdown: starting')
    processpool.stop()
    threadpool.stop()
    print('shutdown: finished')

atexit.register(shutdown_pools_at_exit)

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
futures = []
for func in (foo, bar, bad):
    futures.append(pool.schedule(func))


# announce that we're not accepting any new tasks,
# but let pending ones complete.
pool.close()

# now timeout any pending ones after 5 seconds.
timeout = 5
start = time.time()
while time.time() - start < timeout:
    if all(future.done() for future in futures):
        print(f"All futures finished successfully.")
        break
    time.sleep(0.01)
else:
    # timeout
    for future in futures:
        if not future.done():
            future.cancel()
            print(f'future hung and was cancelled: {future}')
        else:
            print(f'future finished successfully: {future}')

print('all done')

