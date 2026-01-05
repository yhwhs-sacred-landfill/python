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

import numpy as np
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
        with os.fdopen(r, 'rb') as fp:
            ret = pickle.loads(fp.read())
        t = child_runner(n-1)
        val = ret*child(n-1)
        t.result()
        os.waitpid(pid, 0)
        return val
    else:
        os.close(r)
        ret = n*np.sum(np.arange(50000000)) % 100_000_000
        with os.fdopen(w, 'wb') as fp:
            pickle.dump(ret, fp)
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

futs = [child_runner(n) for n in range(7)]
results = [fut.result() for fut in futs]
print(f"Got message from child: {results}")
