#!/usr/bin/env python3

import os
import sys
import time
import pickle
import random
import _thread
import threading
import concurrent.futures
import multiprocessing as mp

import pids
from destiny import ThreadDestiny, ProcessDestiny

def child(n):
    if n == 0:
        return 1
    r, w = os.pipe()
    print("forking!")
    local.state.append('f')
    if pid := os.fork():
        os.close(w)
        fp = os.fdopen(r, 'rb')
        ret = int.from_bytes(fp.read(), 'little')
        fp.close()
        t = child_runner(n-1)
        val = ret*child(n-1)
        t.result()
        return val
    else:
        os.close(r)
        fp = os.fdopen(w, 'wb')
        ret = n
        bytes = ret.to_bytes(8, 'little')
        fp.write(bytes)
        fp.close()
        os._exit(0)

class _thread_local(threading.local):
    state = []

local = _thread_local()
def print_state():
    print(os.getpid(), threading.get_native_id(), ''.join(local.state))

def child_runner(n):
    def forking_thread(n):
        local.state.append('t')
        print_state()
        return child(n)
    print("threading!")
    t = ThreadDestiny(forking_thread, n).start()
    return t

for _ in range(5):
    futs = [child_runner(n) for n in range(10)]
    results = [fut.result() for fut in futs]
    print(f"Got message from child: {results}")
