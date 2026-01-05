#!/usr/bin/python3

"""
A concurrency model built on top of generators.
"""

import time
from collections import deque

class Scheduler:

    def __init__(self):
        self.ready = deque()
        self.current = None

    def add_task(self, gen):
        self.ready.append(gen)

    def run(self):
        while self.ready:
            try:
                self.current = self.ready.popleft()
                next(self.current)
                if self.current:
                    self.ready.append(self.current)
            except StopIteration:
                pass

def countdown(n):
    while n >= 0:
        print('Down', n)
        time.sleep(0.01)
        yield n
        n -= 1

def countup(stop):
    n = 0
    while n <= stop:
        print('Up', n)
        time.sleep(0.01)
        yield n
        n += 1


sched = Scheduler()
sched.add_task(countdown(5))
sched.add_task(countup(5))
sched.run()
