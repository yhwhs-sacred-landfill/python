#!/usr/bin/python3

"""
A concurrency model built on top of generators.
"""

import time
import heapq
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
        self.sequence = 0
        self.sleeping = []

    async def sleep(self, delay):
        # The current coroutine wants to sleep. How??
        deadline = time.time() + delay
        self.sequence += 1
        heapq.heappush(self.sleeping, (deadline, self.sequence, self.current))
        self.current = None
        await switch()

    def add_task(self, coro):
        self.ready.append(coro)

    def run(self):

        while self.ready or self.sleeping:

            if not self.ready:
                deadline, _, coro = heapq.heappop(self.sleeping)
                delta = deadline - time.time()
                if delta > 0:
                    time.sleep(delta)
                self.ready.append(coro)

            self.current = self.ready.popleft()
            try:
                self.current.send(None) # send to a coroutine
                # we need to check self.current even though we just sent it a 
                # value, because the previous self.current coroutine may have
                # asked to block, in which case it will have set self.current
                # to None, and deposited itself on the queue of sleeping tasks.
                if self.current:
                    self.ready.append(self.current)
            except StopIteration:
                pass

async def countdown(n):
    while n >= 0:
        print('Down', n)
        await sched.sleep(0.1)
        n -= 1

async def countup(stop):
    n = 0
    while n <= stop:
        print('Up', n)
        await sched.sleep(0.1)
        n += 1


sched = Scheduler()
sched.add_task(countdown(5))
sched.add_task(countup(5))
sched.run()
