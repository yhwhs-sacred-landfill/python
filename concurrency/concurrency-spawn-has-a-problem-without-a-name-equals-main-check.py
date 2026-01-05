#!/usr/bin/env python3

import os
import multiprocessing as mp
mp.set_start_method('spawn', force=True)

def foo(x):
    return x**2


#os.system("touch " + mp.current_process().name)
print(__name__)

with mp.Pool(mp.cpu_count()) as pool:
    pool.map(foo, range(8))

if __name__ == '__main__':
    with mp.Pool(mp.cpu_count()) as pool:
        pool.map(foo, range(8))

