#!/usr/bin/python3

from time import sleep
from queue import Queue
from random import random
from threading import Thread
import numpy as np

def producer(q, n):
    for i in range(n):
        naptime = np.random.exponential(scale = 0.002)
        print(f"producer will sleep for {naptime}")
        sleep(naptime)
        print(f"producer now producing new item")
        q.put(i)
    q.put(None)

def consumer(q):
    while True:
        print(f"\tconsumer waiting... ")
        item = q.get()
        if item is None:
            break
        else:
            print(f"\tconsumer got {item}")

q = Queue()
Thread(target=producer, args=(q, 1000)).start()
Thread(target=consumer, args=(q,)).start()

