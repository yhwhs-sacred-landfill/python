#!/usr/bin/python3

from multiprocessing import Process, Pipe

def f(connection):
    connection.send([42, None, 'hello'])
    connection.close()

parent, child = Pipe()

p = Process(target=f, args=(child,))
p.start()
x = parent.recv()
p.join()

print(x)
