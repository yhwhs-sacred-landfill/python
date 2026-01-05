#!/usr/bin/python3

"""
Let's implement an async queue.
"""

import time
import heapq
from collections import deque

class QueueClosed(Exception):
    pass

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

        # Priority queue. Makes sure we always remove the
        # sleeping item with the closest deadline.
        heapq.heappush(self.sleeping, (deadline, self.sequence, func))

    def run(self):
        while self.ready or self.sleeping:
            if not self.ready:
                # find the nearest deadline
                deadline, _, func = heapq.heappop(self.sleeping)
                delta = deadline - time.time()
                if delta > 0:
                    time.sleep(delta) # only blocking operation.
                self.ready.append(func)
            while self.ready:
                func = self.ready.popleft()
                func()

class Result:

    def __init__(self, value=None, exc=None):
        self.value = value
        self.exc = exc

    def result(self):
        if self.exc:
            raise self.exc
        else:
            return self.value


class AsyncQueue:

    def __init__(self):
        self.items = deque()
        self.waiting = deque()
        self._closed = False

    def close(self):
        self._closed = True
        self._schedule_waiting() # schedule all waiting tasks

    def _schedule_waiting(self):
        while self.waiting:
            func = self.waiting.popleft()
            sched.call_soon(func)

    def _schedule_one_waiting(self):
        if self.waiting:
            func = self.waiting.popleft()
            sched.call_soon(func)

    def put(self, item):
        if self._closed:
            raise QueueClosed()
        self.items.append(item)
        self._schedule_one_waiting()

    def get(self, callback):
        if self.items:
            callback(Result(value=self.items.popleft()))
        else:
            # No items available: must wait.
            if self._closed:
                #print('In get, queue is closed')
                callback(Result(exc=QueueClosed()))
            else:
                #print('In get, queue is not closed')
                self.waiting.append(lambda: self.get(callback))


def producer(q, count):
    def _run(n):
        if n < count:
            print('Producing', n)
            q.put(n)
            sched.call_later(0.1, lambda: _run(n+1))
        else:
            print('Producer done')
            q.close()
    _run(0)

def consumer(q):
    def _consume(result):
        try:
            item = result.result()
            print('Consuming', item)
            sched.call_later(0.2, lambda: consumer(q))
        except QueueClosed:
            print('Consumer done')
    q.get(callback = _consume)


sched = Scheduler()
q = AsyncQueue()
sched.call_soon(lambda: producer(q, 10))
sched.call_soon(lambda: consumer(q,))
sched.run()

