#!/usr/bin/env python3

import os
import sys
import numba
import numpy as np
import pandas as pd
import multiprocessing.shared_memory as shared_memory

@numba.jit(nopython=True)
def initialize(array):
    for n in range(len(array)):
        array[n] = n**2 % 10
    return array

dtype = np.uint64
dtype_size = dtype().nbytes
shm = shared_memory.SharedMemory(name='array', create=False)
num_elements = shm.size//dtype_size
array = np.ndarray(num_elements, dtype=dtype, buffer=shm.buf)

# the array doesn't really take up 10 GB until we call this:
array = initialize(array)

# Now let's see what copies it.

# This takes only 250 *microseconds*, so it's not copying the thing.
series = pd.Series(array)
n = len(series)
series[:n//2]   # doesn't copy

class FancySeries(pd.Series):
    def new_method(self):
        return self**2


series2 = FancySeries(series)   # still doesn't copy
series2.iloc[n//2] = 42         # also doesn't copy whole array
assert series.iloc[n//2] == 42
shm.close()
