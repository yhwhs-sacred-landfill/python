#!/usr/bin/python3

"""
Concurrency with callbacks.
"""

import time
from collections import deque

class Scheduler:

    def __init__(self):
        self.ready = deque()

    def call_soon(self, func):
        self.ready.append(func)

    def run(self):
        while self.ready:
            func = self.ready.popleft()
            func()

sched = Scheduler()

def countdown(n):
    if n > 0:
        print('Down', n)
        time.sleep(2)
        sched.call_soon(lambda: countdown(n-1))

def countup(stop):
    def run(x):
        if x < stop:
            print('Up', x)
            time.sleep(1)
            sched.call_soon(lambda: run(x+1))
    run(0)

sched.call_soon(lambda: countdown(5))
sched.call_soon(lambda: countup(5))
sched.run()


