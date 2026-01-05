#!/usr/bin/env python3

import os
import sys
import time
import pickle
import _thread
import threading
import concurrent.futures
import multiprocessing as mp
from concurrent.futures import Future

def exiting():
    sys.stdout.write(b'\n')

import atexit
atexit.register(exiting)
threading._register_atexit(exiting)


def child(n):
    if n == 0:
        return 1
    r, w = os.pipe()
    print("forking!")
    local.state.append('f')
    if pid := os.fork():
        os.close(w)
        with os.fdopen(r, 'rb') as fp:
            ret = int.from_bytes(fp.read(), 'little')
        return ret*(child_runner(n-1).result())
    else:
        os.close(r)
        ret = n
        bytes = ret.to_bytes(8, 'little')
        with os.fdopen(w, 'wb') as fp:
            fp.write(bytes)
        child_runner(n-1).result()
        print_state()
        os._exit(0)

class _local(threading.local):
    state = []

local = _local()
def print_state():
    print(os.getpid(), threading.get_native_id(), ''.join(local.state))

def child_runner(n):
    future = Future()
    def forking_setter(fut):
        msg = child(n) # forks like a bastard
        fut.set_result(msg)
    local.state.append('t')
    print_state()
    print("threading!")
    t = threading.Thread(target=forking_setter, args=(future,))
    t.start()
    t.join()
    return future

for n in range(10):
    futs = [child_runner(n) for n in range(10)]
    results = [fut.result() for fut in futs]
    print(f"Got message from child: {results}")

while mp.active_children() or len(threading.enumerate()) > 1:
    time.sleep(1)

