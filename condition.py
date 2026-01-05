#!/usr/bin/env python3

import os
import sys
import time
import _thread
import threading

cond = threading.Condition()

def setter():
    print('setter born')
    time.sleep(0.2)
    with cond:
        print('setter acquired lock')
        time.sleep(3)
        cond.notify_all()
    print('setter release lock')

def getter():
    print('getter born')
    with cond:
        print('getter acquired lock')
        if random.randint():
        cond.wait()
    print('getter release lock')

funcs = [getter, getter, setter]
ts = [threading.Thread(target=func) for func in funcs]
[t.start() for t in ts]
[t.join() for t in ts]
