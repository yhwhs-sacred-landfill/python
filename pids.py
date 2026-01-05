#!/usr/bin/env python3

__all__ = [
    'getppid',
    'getpgrp',
    'getpid',
    'gettid',
    'getident',
    'getdepth',
    'context',
    'print_context',
    'in_main_process',
    'in_main_thread',
]

"""
    PRINCIPLES
    ==========
    * grp == pid for the "top level" process in a process group.
    * tid == pid for the "top level" thread in a process.
    * getident is different for different threads running concurrently,
        but is aggressively re-used for threads running sequentially.

"""

import os
import sys
import time
import pickle
import signal
import _thread
import threading
import concurrent.futures
import multiprocessing as mp

try:
    import psutil
    _HAVE_PSUTIL = True
except:
    _HAVE_PSUTIL = False
    
#mp.set_start_method('spawn', force=True)

### Process and Thread and Group and Parent Ids

def getppid(pid=None):
    if pid is None:
        return os.getppid()
    else:
        if _HAVE_PSUTIL:
            return psutil.Process(pid).ppid()
        else:
            return '???'

def getpgrp():
    pgid = os.getpgid(os.getpid())
    pgrp = os.getpgrp()
    if pgid != pgrp:
        raise RuntimeError(f"pgid={pgid} != pgrp={pgrp}")
    return pgrp

def getpid():
    return os.getpid()

def gettid():
    tid1 = _thread.get_native_id()
    tid2 = threading.get_native_id()
    if tid1 != tid2:
        raise RuntimeError(f"WARNING: tid1={tid1} != tid2={tid2}")
    return tid1

def getident():
    return threading.get_ident()

def getdepth():
    if not _HAVE_PSUTIL:
        # need getppid with argument support,
        # or else the while loop below would
        # loop forever.
        return '???'
    n = 0
    pid = getpid()
    grp = getpgrp()
    while pid != grp:
        n += 1
        pid = getppid(pid)
    return n

### Helper for getting colored info on current task

class context:

    def __new__(cls):
        self = object.__new__(cls)
        for key, val in self.__class__.__dict__.items():
            if not key.startswith('get'):
                continue
            setattr(self, f"_{key}", val(self))
        self._depth = getdepth()
        return self

    def __repr__(self):
        chunks = []
        dct = {}
        for key in self.__class__.__dict__:
            if not key.startswith('get'):
                continue
            val = getattr(self, f"_{key}")
            dct[key] = val
        values = assign_colors(list(dct.values()))
        dct = {k:v for k,v in zip(dct.keys(), values)}
        chunks = [f"{k}={v}" for k,v in dct.items()]
        result = ', '.join(chunks)
        return f"(depth={self._depth}) {result}"

    def getppid(self):
        return getppid()

    def getpgrp(self):
        return getpgrp()

    def getpid(self):
        return getpid()

    def gettid(self):
        return gettid()

    def getident(self):
        return getident()

def print_context(*args):
    print(*args, context())

def in_main_process():
    """ We're in the main process iff pid == grp. """
    pid = getpid()
    grp = getpgrp()
    return pid == grp

def in_main_thread():
    """ We're in the main thread iff pid == tid """
    pid = getpid()
    tid = gettid()
    return pid == tid


### colors for context repr

_ansi_colors = dict(
    black        = "\033[01;30m",
    red          = "\033[01;31m",
    green        = "\033[01;32m",
    yellow       = "\033[01;33m",
    blue         = "\033[01;34m",
    purple       = "\033[01;35m",
    cyan         = "\033[01;36m",
    gray         = "\033[01;37m",
    white        = "\033[01;39m",
    end          = "\033[00m",
)
def assign_colors(args):
    itercolors = iter(['purple', 'blue', 'green', 'yellow', 'red', 'cyan', 'white'])
    value_to_color = {}
    results = []
    off = _ansi_colors['end']
    for arg in args:
        if arg not in value_to_color:
            color = _ansi_colors[next(itercolors)]
            value_to_color[arg] = f"{color}{arg}{off}"
        ident = value_to_color[arg]
        results.append(ident)
    return results


