#!/usr/bin/env python3

"""
    nogil

    How to use threading primitives in nogil python.
"""

import enum
import time
import random
import threading
import collections

### Threading primitives should be fuzz enabled

FUZZ_SCALE = 0

def set_fuzz_scale(t):
    global FUZZ_SCALE
    FUZZ_SCALE = t

def fuzz():
    time.sleep(FUZZ_SCALE*random.random())


### Plural threads object with singular interface

class Threads(list):

    def start(self):
        for t in self:
            t.start()

    def join(self, timeout=None):
        for t in self:
            t.join(timeout=timeout)

    def is_alive(self):
        return any(t.is_alive() for t in self)


### Fuzzy Locks

class FuzzyRLock(threading._RLock):

    def acquire(self, blocking=True):
        fuzz()
        result = super().acquire(blocking=blocking)
        fuzz()
        return result

    def release(self):
        fuzz()
        result = super().release()
        fuzz()
        return result

class FuzzyCondition(threading.Condition):

    def wait(self, timeout=None):
        fuzz()
        result = super().wait(timeout=timeout)
        fuzz()
        return result

    def notify(self, n):
        fuzz()
        result = super().notify(n)
        fuzz()
        return result


### Condition

class ReadersAndWriters:

    """
        Example of multiple notifier / multiple waiter
        usage of a condition variable in nogil python.
    """

    # the redundant logic in reader() and writer() are fundamental.
    # if we write:
    #
    #   while not done():
    #       ...
    #       with condition:
    #           condition.wait()
    #
    # the condition.wait() line may be evaluated only after
    # a long period of waiting, and the world may have changed
    # during that period. if instead we write:
    # 
    #   while not done():
    #       a
    #       b
    #       c
    #       with condition:
    #           if done(): break
    #           self.condition.wait()
    #
    # then we may not need to acquire the condition variable
    # here either, because a, b, and c may have taken some
    # time.
    #
    # in general, whenever you're about to do an expensive
    # wait or block: check to make sure you need to do it.
    #
    # where should you check?
    #
    # *right before you block*
    #

    def __init__(self, num_readers=1, num_writers=1):
        self.condition = FuzzyCondition(FuzzyRLock())
        self.readers = Threads([threading.Thread(target=self.reader) for n in range(num_readers)])
        self.writers = Threads([threading.Thread(target=self.writer) for n in range(num_writers)])
        self.results = collections.deque()
        self.buffer = collections.deque()
        self._done = False
        self.chunksize = 10

    def start(self):
        self.writers.start()
        self.readers.start()

    def shutdown(self):
        print('shutdown start')
        with self.condition:
            self._done = True
        self.writers.join()
        print('shutdown writers')
        with self.condition:
            self.condition.notify(len(self.readers))
        print('readers notified')
        self.readers.join()
        print('readers joined')

    def done(self):
        fuzz()
        return self._done

    def reader(self):

        while not self.done():
            with self.condition:
                if self.done(): break
                self.condition.wait()
                if self.done(): break
                s = [self.buffer.popleft() for _ in range(self.chunksize)]

            self.results.append(sum(s))
            self.compute()

    def writer(self):
        while not self.done():

            num = random.choice([1,2,3])
            buf = [1 for _ in range(num*self.chunksize)]
            self.compute()

            with self.condition:
                self.buffer.extend(buf)
                self.condition.notify(num)

    def compute(self):
        for n in range(1000):
            pass

def example_use_readers_and_writers():
    set_fuzz_scale(0.00)
    r = random.randrange(1, 1000)
    w = random.randrange(1, 1000)
    #r = 1000
    #w = 1000
    print(r, w)
    t = ReadersAndWriters(num_readers=r, num_writers=w)
    t.start()
    time.sleep(2)
    t.shutdown()
    #print(t.results)
    print('all good:', all(x==t.chunksize for x in t.results))

if __name__ == '__main__':
    example_use_readers_and_writers()

