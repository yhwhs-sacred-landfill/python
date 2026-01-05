#!/usr/bin/python3

import sys, time
import numpy as np
import multiprocessing as mp

class JProcess(mp.Process):

    lock    = mp.Semaphore(mp.cpu_count())

    _list   = []
    @classmethod
    def register(cls, self):
        cls._list.append(self)
        return len(cls._list)

    all     = classmethod(lambda c: c._list)
    alive   = classmethod(lambda c: [p for p in c.all() if p.is_alive()])
    dead    = classmethod(lambda c: [p for p in c.all() if p.is_dead()])
    is_dead = lambda self: not self.is_alive()

    def __init__(self, target = None, args = ()):
        mp.Process.__init__(self, target = target, args = args)
        self.target  = target
        self.queue   = mp.Queue()
        self.results = []
        self.number  = self.register(self)

def funky():

    self = mp.current_process()
    self.lock.acquire()

    # Seed the PRNG with the (32-bit) hash of our process name
    np.random.seed(hash(self.name) % (2**32))

    result = np.random.normal(loc = 0, scale = 10, size = 1000000)
    self.queue.put(result)

    result = np.random.normal(loc = 0, scale = 10, size = 1000000)
    self.queue.put(result)

    # spin until our messages were received, then die
    while self.queue.qsize() > 0:
        pass

    self.lock.release()
    return

procs = 100
for i in range(procs):
    JProcess(target=funky).start()

while mp.active_children():
    # print("ACTIVE CHILDREN: %s" % len(mp.active_children()))
    for p in mp.active_children():
        while p.queue.qsize() > 0:
            msg = p.queue.get()
            p.results.append(msg)
            print("%s sent: [%s ...]" % (p.name, msg[0]))


# [print(len(p.results)) for p in JProcess.all()]
