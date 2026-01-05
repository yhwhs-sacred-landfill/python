#!/usr/bin/env python3

import time
import random
import weakref
import threading

def func(n):
    time.sleep(random.random())

def callback(wr):
    print(f'callback: wr={wr}')
    return 42

def threads():
    ts = [threading.Thread(target=func, args=(n,)) for n in range(10)]
    ws = [weakref.ref(t, callback) for t in ts]
    [t.start() for t in ts]
    return ws

ws = threads()

alive = True
while alive:
    print(f"==========")
    alive = False
    for w in ws:
        r = w()
        if r is not None:
            alive = True
            print(r)
        del r
