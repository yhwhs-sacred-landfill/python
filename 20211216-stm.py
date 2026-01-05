#!/usr/bin/env python3

import string
import random
import threading
from collections import deque

import flock

class stmdict(dict):

    def __init__(self, **kwds):
        self._dict = kwds
        self._owner = None
        self._lock = flock.FLock()

    def _get(self, *args):
        if not args: args = self._dict.keys()
        return {arg:self._dict[arg] for arg in args}

    def get(self, *args):
        with self._lock:
            #before = id(self._dict)
            read = self._get(*args)
            #after = id(self._dict)
            #if before == after:
            #    break
            #    #print(f"got it.")
            #else:
            #    pass #print(f"dict was updated during a read. trying again.")
        return read

    def set(self, **kwds):
        with self._lock:
            #self._owner = threading.get_native_id()
            #old = self._dict
            dct = self._get()
            dct.update(kwds)
            self._dict = dct
            #if self._owner == threading.get_native_id():
            #    break
            #else:
            #    self._dict = old # undo it
            return

def writer(dct):
    while True:
        d = dct.get()
        n = random.randint(-10, 10)
        d2 = {k:v+n for k,v in d.items()}
        dct.set(**d2)

def reader(dct):
    while True:
        d = dct.get()
        if d['b'] - d['a'] != 42:
            raise ValueError("Fuck!", d)
        print(threading.get_native_id(), 'all good')

stm = stmdict(a=42, b=84)
ws = [threading.Thread(target=writer, args=(stm,)) for t in range(4)]
rs = [threading.Thread(target=reader, args=(stm,)) for t in range(4)]
[r.start() for r in rs]
[w.start() for w in ws]
[r.join() for r in rs]
[w.join() for w in ws]
