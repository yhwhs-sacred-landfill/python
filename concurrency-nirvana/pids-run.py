#!/usr/bin/env python3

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
import psutil
import signal
import _thread
import threading
import concurrent.futures
import multiprocessing as mp

#mp.set_start_method('spawn', force=True)

import colors

def assign_colors(args):
    itercolors = iter([colors.purple, colors.blue, colors.green, colors.yellow, colors.red])
    value_to_color = {}
    results = []
    for arg in args:
        if arg not in value_to_color:
            color = next(itercolors)
            value_to_color[arg] = color(str(arg))
        ident = value_to_color[arg]
        results.append(ident)
    return results

### Process and Thread and Group and Parent Ids

def getppid(pid=None):
    if pid is None:
        return os.getppid()
    else:
        try:
            return psutil.Process(pid).ppid()
        except:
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
    n = 0
    pid = getpid()
    grp = getpgrp()
    while pid != grp:
        n += 1
        pid = getppid(pid)
    return n

### Helper for getting colored info on current task

class current_task:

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
        return f"({self._depth}) {result}"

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


def current(*args):
    print(*args, current_task())

def current_then_sleep():
    print(current_task())
    time.sleep(1)

def print_funcname():
    funcname = sys._getframe(1).f_code.co_name
    padding = ' '*(20 - len(funcname))
    colorname = colors.white(funcname)
    return print(f"{colorname}: {padding}", end=f'')

### Contexts in which to check properties of the current task

def in_main():
    print_funcname()
    current()

def in_python_thread():
    print_funcname()
    t = threading.Thread(target=current)
    t.start()
    t.join()

def in_python_process():
    print_funcname()
    p = mp.Process(target=current)
    p.start()
    p.join()

def in_raw_thread():
    print_funcname()
    lock = _thread.allocate_lock()
    lock.acquire()
    def current_with_lock(lock):
        current()
        lock.release()
    _thread.start_new_thread(current_with_lock, (lock,))
    lock.acquire()
    lock.release()

def in_raw_process():
    print_funcname()
    r, w = os.pipe()
    if os.fork():
        os.close(w)
        rp = os.fdopen(r, 'rb')
        result = pickle.loads(rp.read())
        print(result)
    else:
        os.close(r)
        result = current_task()
        wp = os.fdopen(w, 'wb')
        bytes = pickle.dumps(result)
        wp.write(bytes)
        wp.flush()
        wp.close()
        os._exit(0)

def in_raw_process2():
    print_funcname()
    sys.stdout.flush()
    lock = mp.Semaphore(1)
    lock.acquire()
    if os.fork():
        lock.acquire()
    else:
        current()
        sys.stdout.flush()
        lock.release()
        sys.exit(0)

def in_threadpool():
    print_funcname()
    with concurrent.futures.ThreadPoolExecutor(1) as pool:
        fut = pool.submit(current)
        return fut.result()

def in_processpool():
    print_funcname()
    with concurrent.futures.ProcessPoolExecutor(1) as pool:
        fut = pool.submit(current)
        return fut.result()

def in_simultaneous_python_threads(n=3):
    print_funcname()
    print()
    ts = [threading.Thread(target=current_then_sleep) for n in range(n)]
    [t.start() for t in ts]
    [t.join() for t in ts]

def in_simultaneous_python_processes(n=3):
    print_funcname()
    print()
    ps = [mp.Process(target=current_then_sleep) for n in range(n)]
    [p.start() for p in ps]
    [p.join() for p in ps]

def in_consecutive_python_threads(n=3):
    print_funcname()
    print()
    ts = [threading.Thread(target=current) for n in range(n)]
    for t in ts:
        t.start()
        t.join()

def in_consecutive_python_processes(n=3):
    print_funcname()
    print()
    ts = [mp.Process(target=current) for n in range(n)]
    for t in ts:
        t.start()
        t.join()


def do_in_python_thread(w):
    t = threading.Thread(target=current)
    t.start()
    t.join()
    w.send(b"")

def in_thread_of_process():
    print_funcname()
    r, w = mp.Pipe()
    p = mp.Process(target=do_in_python_thread, args=(w,))
    p.start()
    p.join()
    r.recv()

def in_thread_of_ppool():
    print_funcname()
    r, w = mp.Pipe()
    with concurrent.futures.ProcessPoolExecutor(1) as pool:
        future = pool.submit(do_in_python_thread, w)
        result = future.result()
    r.recv()
    return result

def _do_in_process_pool(w):
    with concurrent.futures.ProcessPoolExecutor(1) as pool:
        future = pool.submit(current)
        result = future.result()
    w.send(b"")
    return result

def _do_in_python_process(w):
    p = mp.Process(target=current)
    p.start()
    p.join()
    w.send(b"")

def in_process_of_thread():
    print_funcname()
    r, w = mp.Pipe()
    t = threading.Thread(target=_do_in_python_process, args=(w,))
    t.start()
    t.join()
    r.recv()

def in_ppool_of_thread():
    print_funcname()
    r, w = mp.Pipe()
    t = threading.Thread(target=_do_in_process_pool, args=(w,))
    t.start()
    t.join()
    r.recv()

def banner(s):
    left = right = '###'
    top = bot = '#'*(3+1+len(s)+1+3)
    print(top)
    print(f"{left} {s} {left}")
    print(bot)


def _do_in_process(w0):
    p = mp.Process(target=current)
    p.start()
    p.join()
    w0.send(b"")

def in_process_of_process():
    print_funcname()
    r, w = mp.Pipe()
    p = mp.Process(target=_do_in_process, args=(w,))
    p.start()
    p.join()
    r.recv()

def _do_in_thread(w0):
    t = threading.Thread(target=current)
    t.start()
    t.join()
    w0.send(b"")

def in_thread_of_thread():
    print_funcname()
    r, w = mp.Pipe()
    t = threading.Thread(target=_do_in_thread, args=(w,))
    t.start()
    t.join()
    r.recv()

def _do_in_process_of_thread(w0):
    r, w = mp.Pipe()
    t = threading.Thread(target=_do_in_python_process, args=(w,))
    t.start()
    t.join()
    r.recv()
    w0.send(b"")

def in_process_of_thread_of_process():
    print_funcname()
    r, w = mp.Pipe()
    p = mp.Process(target=_do_in_process_of_thread, args=(w,))
    p.start()
    p.join()
    r.recv()

def _do_in_thread_of_process(w0):
    r, w = mp.Pipe()
    p = mp.Process(target=do_in_python_thread, args=(w,))
    p.start()
    p.join()
    r.recv()
    w0.send(b"")

def in_thread_of_process_of_thread():
    print_funcname()
    r, w = mp.Pipe()
    t = threading.Thread(target=_do_in_thread_of_process, args=(w,))
    t.start()
    t.join()
    r.recv()

def _do_in_thread_of_process_of_thread(w0):
    r, w = mp.Pipe()
    t = threading.Thread(target=_do_in_thread_of_process, args=(w,))
    t.start()
    t.join()
    r.recv()
    w0.send(b"")

def in_process_of_thread_of_process_of_thread():
    print_funcname()
    r, w = mp.Pipe()
    t = threading.Thread(target=_do_in_process_of_thread_of_process, args=(w,))
    t.start()
    t.join()
    r.recv()

def _do_in_process_of_thread_of_process(w0):
    r, w = mp.Pipe()
    t = mp.Process(target=_do_in_process_of_thread, args=(w,))
    t.start()
    t.join()
    r.recv()
    w0.send(b"")

def in_thread_of_process_of_thread_of_process():
    print_funcname()
    r, w = mp.Pipe()
    p = mp.Process(target=_do_in_thread_of_process_of_thread, args=(w,))
    p.start()
    p.join()
    r.recv()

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

def in_grandchild_process():
    """ We're in a (great)^n grandchild process (n >= 0)
        iff we're not in the main process AND par != grp.
    """
    par = getppid()
    grp = getpgrp()
    return (not in_main_process()) and (par != grp)


def in_main_thread_of_main_process():
    return in_main_process() and in_main_thread()

### trying to hook join and acquire
from collections import deque
def join(ts):
    #for t in ts:
    #    t.join()
    #return

    if not isinstance(ts, (list,  tuple, set, deque)):
        ts = list(ts)
    funcname = sys._getframe(1).f_code.co_name
    print(f"{funcname} called pids.join")
    joined = []
    unjoined = list(ts)
    maxtries = 100
    tries = 0
    while unjoined and tries < maxtries:
        t = unjoined.pop()
        try:
            t.join(0)
        except:
            continue
        if t.is_alive():
            unjoined = [t, *unjoined]
        tries += 1

def acquire(lock):
    lock.acquire()

### /trying to hook join and acquire
    
if __name__ == '__main__':
    banner('MAIN')
    in_main()
    print()

    banner("MAIN -> THREADS")
    in_raw_thread()
    in_python_thread()
    in_threadpool()
    #in_simultaneous_python_threads()
    #in_consecutive_python_threads()
    print()

    banner("MAIN -> PROCESSES")
    in_raw_process()
    in_python_process()
    in_processpool()
    #in_simultaneous_python_processes()
    #in_consecutive_python_processes()
    print()

    banner("MAIN -> PROCESSES -> THREADS")
    in_thread_of_process()
    in_thread_of_ppool()
    print()

    banner("MAIN -> THREADS -> PROCESSES")
    in_process_of_thread()
    in_ppool_of_thread()
    print()

    banner("MAIN -> THREADS -> THREADS")
    in_thread_of_thread()
    print()

    banner("MAIN -> PROCESSES -> PROCESSES")
    in_process_of_process()
    print()

    banner("MAIN -> PROCESSES -> THREADS -> PROCESSES")
    in_process_of_thread_of_process()
    print()

    banner("MAIN -> THREADS -> PROCESSES -> THREADS")
    in_thread_of_process_of_thread()
    print()

    banner("MAIN -> THREADS -> PROCESSES -> THREADS -> PROCESSES")
    in_process_of_thread_of_process_of_thread()
    print()

    banner("MAIN -> PROCESSES -> THREADS -> PROCESSES -> THREADS")
    in_thread_of_process_of_thread_of_process()
    print()


