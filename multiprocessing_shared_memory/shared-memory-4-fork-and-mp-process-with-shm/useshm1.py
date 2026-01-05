#!/usr/bin/env python3

import os
import sys
import time
import numba
import argparse
import subprocess
import numpy as np
import pandas as pd
import multiprocessing as mp

import shm

@numba.jit(nopython=True)
def initialize(array):
    for n in range(len(array)):
        array[n] = n**2 % (1024*1024)
    return array


def create_series(name, dtype, num_elements):
    array = shm.array(name, dtype, num_elements)
    series = pd.Series(array)
    return series

def attach_series(name, dtype):
    array = shm.array.attach(name, dtype)
    series = pd.Series(array)
    return series

def create(name, dtype, num_elements):
    print(f"create: entering")
    s = create_series(name, dtype, num_elements)
    created.set()
    print(f"create: exiting")

def init(name, dtype, num_elements):
    print(f"init: entering")
    created.wait()
    print(f"init: unblocked")
    s = attach_series(name, dtype)
    s = initialize(s.values)
    initialized.set()
    print(f"init: exiting")


if __name__ == '__main__':


    # self = os.path.realpath(sys.argv[0])

    name = 'array'
    dtype = np.uint64
    num_elements = int((10/dtype().nbytes)*2**30) # 10GB

    created = mp.Event()
    initialized = mp.Event()

    #pid = os.fork()
    #if pid == 0:
    #    create(name, dtype, num_elements)
    #    shm.attach(name).close()
    #    sys.exit(0)
    p1 = mp.Process(target=create, args=(name, dtype, num_elements))
    p1.start()

    # wait until created
    #pid = os.fork()
    #if pid == 0:
    #    init(name, dtype, num_elements)
    #    shm.attach(name).close()
    #    sys.exit(0)
    p2 = mp.Process(target=init, args=(name, dtype, num_elements))
    p2.start()

    #pid, status = os.waitpid(pid, 0)
    #print(f"pid={pid}, status={status}")

    created.wait()
    s = attach_series(name, dtype)
    print(s)

    initialized.wait()
    print(f"main: unblocked")
    # wait until initialized
    print(s)

    smem = shm.attach(name)
    smem.close()
    smem.unlink()

