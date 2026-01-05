#!/usr/bin/python3

"""
A concurrency model built on top of generators.
"""

import time
from collections import deque

class Awaitable:
    def __await__(self):
        yield

def switch():
    return Awaitable()


class Scheduler:

    def __init__(self):
        self.ready = deque()
        self.current = None

    def add_task(self, coro):
        self.ready.append(coro)

    def run(self):
        while self.ready:
            try:
                self.current = self.ready.popleft()
                self.current.send(None) # send to a coroutine
                if self.current:
                    self.ready.append(self.current)
            except StopIteration:
                pass

async def countdown(n):
    switcher = switch()
    while n >= 0:
        print('Down', n)
        time.sleep(0.1)
        await switcher # same coro each time (either works)
        n -= 1

async def countup(stop):
    n = 0
    while n <= stop:
        print('Up', n)
        time.sleep(0.1)
        await switch() # different coro each time (either works)
        n += 1


sched = Scheduler()
sched.add_task(countdown(5))
sched.add_task(countup(5))
sched.run()
