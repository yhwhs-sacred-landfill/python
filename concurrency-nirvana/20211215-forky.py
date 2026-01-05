#!/usr/bin/env python3

"""
    I can't make this deadlock without intentionally
    making bad decisions. I need to just reimplement
    concurrent.futures.
"""

import os
import sys
import time
import select
import pickle
import random
import struct
import _thread
import concurrent.futures
import multiprocessing as mp

def work(n):
    #time.sleep(random.random())
    r = n**2
    #print(n, r)
    return r

def forker(n, func, *args, **kwds):
    r, w = os.pipe()
    if pid := os.fork():
        os.close(w)
    else:
        os.close(r)
        try:
            rtyp, rval = 'result', func(*args, **kwds)
        except Exception as exc:
            rtyp, rval = 'exception', exc
        with os.fdopen(w, 'wb') as wp:
            pickle.dump((n, rtyp, rval), wp)
        os._exit(0)
    return r

def processmap(func, args, num_workers):
    results = {}
    RS = (forker(n, func, arg) for n, arg in enumerate(args))
    rs = [next(RS) for n in range(len(args))]
    while len(results) < len(args):
        rfs, wfs, efs = select.select(rs, [], rs)
        for r in rfs:
            with os.fdopen(r, 'rb') as fp:
                n, rtyp, rval = pickle.load(fp)
            if rtyp == 'result':
                results[n] = rval
            elif rtyp == 'exception':
                raise rval
            else:
                raise TypeError
            rs.remove(r)
            try:
                rs.append(next(RS))
            except StopIteration:
                pass
    results = [v for k,v in sorted(results.items())]
    return results

import slang
N = 500
n = 10
with slang.Timing():
    results1 = processmap(work, range(N), n)
with slang.Timing():
    with mp.Pool(n) as pool:
        results2 = pool.map(work, range(N))
with slang.Timing():
    with concurrent.futures.ProcessPoolExecutor(n) as pool:
        results3 = [*pool.map(work, range(N))]

print(results1 == results2)
print(results1 == results3)

