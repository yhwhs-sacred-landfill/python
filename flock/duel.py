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

#lock = mp.Lock()
lock = FLock('stdout')

def banjo():
    while True:
        r = 'r'*random.randint(2, 100)
        with lock:
            print(colors.blue(f"banjo: "), end='')
            sound = f"b{r}n"
            for c in sound:
                print(colors.blue(c), end='')
                block()
            print()


def guitar():
    while True:
        r = 'r'*random.randint(2, 100)
        with lock:
            print(colors.red(f"guitar: "), end='')
            sound = f"b{r}n"
            for c in sound:
                print(colors.red(c), end='')
                block()
            print()

if __name__ == '__main__':

    parser = argparse.ArgumentParser()
    parser.add_argument('instrument')
    config = parser.parse_args(sys.argv[1:])
    if config.instrument == 'banjo':
        bp = mp.Process(target=banjo)
        bp.start()
    elif config.instrument == 'guitar':
        gp = mp.Process(target=guitar)
        gp.start()
    elif config.instrument == 'both':
        p1 = subprocess.Popen("python duel.py banjo", shell=True)
        p2 = subprocess.Popen("python duel.py guitar", shell=True)
        signal.sigwait([signal.SIGINT])
    else:
        print("usage: duel.py [banjo|guitar]")

