#!/usr/bin/env python3

import os
import sys
import time
import fcntl
import signal
import struct
import random
import argparse
import threading
import subprocess
import multiprocessing as mp

import colors

class FLock:

    def __init__(self, name):
        self.name = name
        dirname = f"/dev/shm/alpha"
        self.path = os.path.join(dirname, name.lstrip('/'))
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        self.fp = open(self.path, 'w+')

    def acquire(self, block=True):
        op = fcntl.LOCK_EX
        if not block:
            op |= fcntl.LOCK_NB
        return fcntl.flock(self.fp, op)

    def release(self):
        op = fcntl.LOCK_UN
        return fcntl.flock(self.fp, op)

    __enter__ = acquire
    __exit__ = lambda self, ty, val, tb: self.release()


def block():
    try:
        sys.stdout.flush()
    except:
        print(f"\bdying happy")
        sys.exit(0)


def answer(name):
    with open(name) as fp:
        return fp.read()


def toil(name):
    for n in range(10):
        print(f"thinking hard... {n}")
        time.sleep(1)
    os.system(f"echo cupcake > {name}")
    return answer(name)


def freeride(name):
    return answer(name)


def get(name, retrying=False):
    worker = FLock(f"{name}.work")
    waiter = FLock(f"{name}.wait")
    try:
        if not retrying:
            worker.acquire(block=False)
            waiter.acquire(block=False)
    except BlockingIOError:
        # lazy branch
        waiter.acquire(block=True)
        answer = freeride(name)
    else:
        # responsibility branch
        try:
            answer = toil(name)
            worker.release()
        except:
            answer = get(name, retrying=True)
    waiter.release()
    return answer

if __name__ == '__main__':
    secret = get('hotdog')
    print(f"secret is {secret}")

