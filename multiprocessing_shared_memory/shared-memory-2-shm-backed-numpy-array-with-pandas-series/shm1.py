#!/usr/bin/env python3

import os
import sys
import time
import subprocess
import numpy as np
import multiprocessing as mp
import multiprocessing.shared_memory as shared_memory

dtype = np.uint64
dtype_size = dtype().nbytes
num_elements = int(10*1024*1024*1024//dtype_size)
bufsize = num_elements*dtype_size
shm = shared_memory.SharedMemory(name='array', create=True, size=bufsize)

# run code in other shell
#process = subprocess.Popen("./shm2.py", shell=True)
#process.wait()
os.system("./shm2.py")

array = np.ndarray(num_elements, dtype=dtype, buffer=shm.buf)
series = pd.Series(array)
n = len(series)
assert series.iloc[n//2] == 42

shm.close()
shm.unlink()
