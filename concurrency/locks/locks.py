#!/usr/bin/python3

import time
from threading import Thread, Lock

lock = Lock()

def show(n):
    print(n)
    time.sleep(0.2)
    lock.release()

for n in range(100):
    lock.acquire()
    t = Thread(target=show, args=(n,))
    t.start()
