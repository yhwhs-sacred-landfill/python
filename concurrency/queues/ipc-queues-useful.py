#!/usr/bin/python3

import sys
from multiprocessing import Process, Queue

def pairs(N, steps):
    n   = int(N+1)
    ss  = int(n/steps)
    r   = list(range(0, n, ss)) + [n]
    return zip(r[:-1], r[1:])


class MyProcess(Process):

    def __init__(self, lo, hi, queue):
        super(MyProcess, self).__init__()
        self.lo = lo
        self.hi = hi
        self.queue = queue
        self.total = 0

    def run(self):
        sqr = lambda x: x**2
        chunk = range(self.lo, self.hi)
        self.total = sum(map(sqr, chunk))
        self.queue.put(self.total + self.queue.get())


q = Queue()
q.put(0)

N = 1e8
steps = int(sys.argv[1])

ps = [MyProcess(lo, hi, q) for (lo, hi) in pairs(N, steps)]
[p.start() for p in ps]
[p.join()  for p in ps]
result = q.get()
print(result)
