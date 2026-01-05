#!/usr/bin/env python3

import os
import sys
import time
import numba
import argparse
import subprocess
import numpy as np
import pandas as pd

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

if __name__ == '__main__':

    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['all', 'create', 'init'], default='all')
    config = parser.parse_args(sys.argv[1:])

    name = 'array'
    dtype = np.uint64
    self = os.path.realpath(sys.argv[0])
    num_elements = int((10/dtype().nbytes)*2**30) # 10GB

    if config.action == 'all':
        p1 = subprocess.Popen(f"{self} create", shell=True)
        p2 = subprocess.Popen(f"{self} init", shell=True)
        time.sleep(2)
        s = attach_series(name, dtype)
        print(s)
        while s.iloc[-1].item() == 0:
            time.sleep(1)
            print(f"waiting")
        print(s)
        p1.wait()
        p2.wait()
        shm.get(name).close()
        shm.get(name).unlink()
    elif config.action == 'create':
        print(f"{self} create: entering")
        s = create_series(name, dtype, num_elements)
        time.sleep(10)
        shm.get(name).close()
        shm.get(name).unlink()
        print(f"{self} create: exiting")
    elif config.action == 'init':
        print(f"{self} init: entering")
        time.sleep(1) # wait for create
        s = attach_series(name, dtype)
        s = initialize(s.values)
        time.sleep(10)
        shm.get(name).close()
        shm.get(name).unlink()
        print(f"{self} init: exiting")
