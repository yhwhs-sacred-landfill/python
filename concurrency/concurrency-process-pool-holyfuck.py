#!/usr/bin/python3

import os, time
from multiprocessing import Pool

def piddy(n):
    time.sleep(0.2)
    pid = os.getpid()
    print("%(n)s %(pid)s" % locals())
    return pid

from multiprocessing import Pool, cpu_count
pool = Pool(8)
results = pool.map(piddy, range(100))
print(type(results).__name__, results)
