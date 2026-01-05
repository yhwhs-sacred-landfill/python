#!/usr/bin/python3

from multiprocessing import Process, Queue

def f(queue):
    queue.put([42, None, 'hello'])

q = Queue()
p = Process(target=f, args=(q,))
p.start()
x = q.get()
p.join()

print(x)
