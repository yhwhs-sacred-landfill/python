#!/usr/bin/env python3

import os
import numba
import threading
import numpy as np


@numba.jit(nopython=True, nogil=True)
def worker(array, n, N, mask):
    LEN = len(array)
    start = (LEN*n)//N
    end   = (LEN*(n+1))//N
    for k in range(start, end):
        array[k] ^= mask
    return array

@numba.jit(nopython=True, nogil=True)
def uniquer(array, n, N, counts):
    LEN = len(array)
    start = (LEN*n)//N
    end   = (LEN*(n+1))//N
    for k in range(start, end):
        v = array[k]
        counts[v] += 1
    return counts

N = os.cpu_count()
length = 10_000_000_000
array = np.zeros(shape=length, dtype=np.uint8)
mask1 = 0b10101010
mask2 = 0b01010101
args_list1 = [(array, n, N, mask1) for n in range(N)]
args_list2 = [(array, n, N, mask2) for n in range(N)]
args_list = args_list1 + args_list2
threads = [threading.Thread(target=worker, args=args) for args in args_list]
[t.start() for t in threads]
[t.join() for t in threads]
print('part 1 done')
counts=np.zeros(shape=256, dtype=np.uint64)
args_list = [(array, n, N, counts) for n in range(N)]
threads = [threading.Thread(target=uniquer, args=args) for args in args_list]
[t.start() for t in threads]
[t.join() for t in threads]
print('part 2 done')
