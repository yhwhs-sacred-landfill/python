#!/usr/bin/python3

import os, sys, re, glob
import multiprocessing as mp
import numpy as np

class List(list): pass

objs = [
    List([1,2,3]),
    List([42,7,0]),
    List([8,69,11]),
]

def mutate(obj):
    lock.acquire()
    index = np.random.choice(range(len(obj)))
    obj[index] += np.random.normal(0, 1)
    lock.release()

lock = mp.BoundedSemaphore(mp.cpu_count())

ps = []
pipes = []

for i,obj in enumerate(objs):
    pipe = mp.Pipe()
    pipes.append(pipe[0])
    obj.pipe = pipe[1]
    p = Process(target=mutate, args=(obj,))
    ps.append(p)
    i += 1

msgs = []
[p.start() for p in ps]
while True:
    for p in ps:
        if p.readable:


