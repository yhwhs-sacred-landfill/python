#!/usr/bin/env python3

import os
import fcntl

__all__ = [
    'FLock',
]

class FLock:

    def __init__(self, name):
        self.name = name
        self.path = os.path.join(dirname, name)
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

    def __del__(self):
        self.fp.close()
