#!/usr/bin/python3

"""
The time.sleep() call blocks, bringing the whole event loop
to a halt. In this file, we'll see how to perform the sleep
in a non-blocking way.
"""

import time
import heapq
from collections import deque

class Scheduler:

    def __init__(self):
        self.ready = deque()
        self.sleeping = []
        self.sequence = 0

    def call_soon(self, func):
        self.ready.append(func)

    def call_later(self, delay, func):
        self.sequence += 1
        deadline = time.time() + delay  # expiration time

        # Priority queue
        heapq.heappush(self.sleeping, (deadline, self.sequence, func))
        #self.sleeping.append((deadline, self.sequence, func))
        #self.sleeping.sort() # sort by closest deadline

    def run(self):
        while self.ready or self.sleeping:
            if not self.ready:
                # find the nearest deadline
                deadline, _, func = heapq.heappop(self.sleeping)
                delta = deadline - time.time()
                if delta > 0:
                    time.sleep(delta)
                self.ready.append(func)
            while self.ready:
                func = self.ready.popleft()
                func()

sched = Scheduler()

def countdown(n):
    if n >= 0:
        print('Down', n)
        sched.call_later(0.4, lambda: countdown(n-1))

def countup(stop):
    def run(x):
        if x <= stop:
            print('Up', x)
            sched.call_later(0.1, lambda: run(x+1))
    run(0)

sched.call_soon(lambda: countdown(5))
sched.call_soon(lambda: countup(20))
sched.run()


