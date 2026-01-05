#!/usr/bin/env python3

import os
import time


def cpu_bound(loops=200_000_000):
    start = time.time()
    while loops > 0:
        loops -= 1
    end = time.time()
    duration = end - start
    return duration

def get_disk_for_mountpoint(mountpoint='/'):
    return os.popen("mount | grep ' / ' | cut -f1 -d' '").read().strip()

def io_bound_disk_read(nbytes=1024**3):
    main_disk = get_disk_for_mountpoint()
    os.popen("""echo 3 | sudo tee /proc/sys/vm/drop_caches""").read()
    cmd = f"""sudo head -c $((1024**3)) {main_disk} | wc -c"""
    return int(os.popen(cmd).read().strip())

def kernel_bound(gigs=1, blocksize=1024**2):
    num_bytes = 0
    loops = 0
    bytes_per_gig = 1024**3
    while num_bytes < gigs*bytes_per_gig:
        num_bytes += len(os.urandom(blocksize))
        loops += 1
    return loops

io_bound = io_bound_disk_read

#############

import sys
import threading
import concurrent.futures
import multiprocessing as mp

class context(threading.local):
    def __init__(self, **kwds):
        super().__init__()
        for key, value in kwds.items():
            setattr(self, key, value)

#ctx = context(
#    processpool = concurrent.futures.ProcessPoolExecutor(MAX_PROCESSES),
#    threadpool = concurrent.futures.ThreadPoolExecutor(MAX_THREADS),
#    loop = asyncio.get_event_loop(),
#)


def with_processpool(func):
    @functools.wraps(func)
    def wrapper(*args, **kwds):
        with concurrent.futures.ProcessPoolExecutor(MAX_PROCESSES) as pool:
            sentinel = object()
            varname = 'processpool'
            saved = globals().get(varname, sentinel)
            globals()[varname] = pool
            result = func(*args, **kwds)
            pool.shutdown(wait=True)
            if saved is sentinel:
                del globals()[varname]
            else:
                globals()[varname] = saved
        return result
    return wrapper


def with_threadpool(func):
    @functools.wraps(func)
    def wrapper(*args, **kwds):
        with concurrent.futures.ThreadPoolExecutor(MAX_THREADS) as pool:
            sentinel = object()
            varname = 'threadpool'
            saved = globals().get(varname, sentinel)
            globals()[varname] = pool
            result = func(*args, **kwds)
            pool.shutdown(wait=True)
            if saved is sentinel:
                del globals()[varname]
            else:
                globals()[varname] = saved
        return result
    return wrapper


