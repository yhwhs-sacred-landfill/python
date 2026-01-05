#!/usr/bin/python3

import os, time, random
from threading import Thread, Lock

dt = 0.05
lock = Lock()

def banjo():
    while True:
        lock.acquire()
        time.sleep(dt)
        print("%sDer%s" % ('\033[01;33m', random.randint(0, 15)*" ner"))
        lock.release()
        time.sleep(dt)

def guitar():
    while True:
        lock.acquire()
        time.sleep(dt)
        print("%sBer%s" % ('\033[01;34m', random.randint(0, 15)*" ner"))
        lock.release()
        time.sleep(dt)

Thread(target = banjo).start()
Thread(target = guitar).start()
