#!/usr/bin/python3

import time
from threading import Thread, Semaphore

maxConnections = 5
lock = Semaphore(value = maxConnections)


def show(n):
    lock.acquire()
    print(n)
    # time.sleep(random.uniform(0, 2))
    time.sleep(1)
    lock.release()


for n in range(100):
    t = Thread(target=show, args=(n,))
    t.start()
