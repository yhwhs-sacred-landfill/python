#!/usr/bin/env python3

import os
import sys
import slang
import alpha
import numpy as np
import pandas as pd
import multiprocessing as mp
import multiprocessing.shared_memory as shared_memory

def save_minute_shm(ticker):

    df = load_minute(ticker)[alpha.OHLC]
    ix = df.index.asi8
    vs = df.values

    ixb = ix.tobytes()
    vsb = vs.tobytes()

    shm1 = shared_memory.SharedMemory(name=f'{ticker}_ix', create=True, size=len(ixb))
    shm2 = shared_memory.SharedMemory(name=f'{ticker}_vs', create=True, size=len(vsb))

    shm1.buf[:] = ixb
    shm2.buf[:] = vsb
    #with open(f'/dev/shm/{ticker}_ix', 'wb') as fp:
    #    fp.write(ixb)

    #with open(f'/dev/shm/{ticker}_vs', 'wb') as fp:
    #    fp.write(vsb)

    return (shm1, shm2)

# now load

def load_minute_shm(ticker):
    dtype = np.uint64
    dtype_size = dtype().nbytes
    shm1 = shared_memory.SharedMemory(name=f'{ticker}_ix', create=False)
    num_elements = shm1.size//dtype_size
    ix = np.ndarray(num_elements, dtype=dtype, buffer=shm1.buf)

    dtype = np.double
    dtype_size = dtype().nbytes
    shm2 = shared_memory.SharedMemory(name=f'{ticker}_vs', create=False)
    num_elements = shm2.size//dtype_size
    vs = np.ndarray(num_elements, dtype=dtype, buffer=shm2.buf)

    df = pd.DataFrame(
        data=vs.reshape(-1, 4),
        index=pd.DatetimeIndex(ix),
        columns=alpha.OHLC,
    )
    return df, shm1, shm2

with slang.Timing():
    print(load_minute_shm('SPY'))

