#!/usr/bin/env python3

import os
import time
import random
import threading
from collections import deque

FUZZ_SCALE = 0.00000001

def fuzz():
    time.sleep(FUZZ_SCALE*random.random())

def gettid():
    return threading.get_native_id()

class local(threading.local):
    def __init__(self):
        self.log = []

class Retry(Exception):
    pass

class Cancelled(Exception):
    pass

class MaxRetriesExceeded(Exception):
    pass

class ForkLock(threading._CRLock):

    def __init__(self):
        super().__init__()
        self.pid = os.getpid()

    def acquire(self, *args, **kwds):
        pid = os.getpid()
        if self.pid != pid:
            self._at_fork_reinit()
            self.pid = pid
        return super().acquire(*args, **kwds)


class stm:

    def __init__(self, obj, maxretries=float('inf')):
        self._check_object(obj)
        self._object = obj
        self._owner = None
        self._local = local()
        self._maxretries = maxretries
        self._shutdown = False
        self._lock = ForkLock()

    def _check_object(self, obj):
        return

    def __enter__(self):
        self._owner = gettid()
        self._local.object = self._object

    def __exit__(self, et, ev, tb):
        tid = gettid()
        if self._owner != tid:
            raise Retry

        fuzz()
        if self._local.set:
            with self._lock:
                saved = self._object
                fuzz()
                self._object = self._local.object
                if (self._owner != tid):
                    self._object = saved
                    #self._owner = tid
                    raise Retry


    def _set(self, obj):
        self._check_object(obj)
        self._local.object = obj
        self._local.set = True

    def _get(self):
        s = self._local.object
        self._owner = gettid()
        return s

    def set(self, obj):
        return self.atomically(self._set, obj)

    def get(self):
        return self.atomically(self._get)

    def atomically(self, func, *args, **kwds):
        retries = 0
        self._local.set = False
        maxretries = self._maxretries
        while retries <= maxretries:
            fuzz()
            if self._shutdown:
                raise Cancelled(self._format_exception())
            try:
                with self:
                    result = func(*args, **kwds)
            except Retry:
                retries += 1
                print(f"retry: {func.__name__} tid={gettid()}")
                continue
            else:
                return result
        raise MaxRetriesExceeded(f"maxretries={maxretries}")

    def _format_exception(self, msg=None):
        string = f"{func.__name__} tid={gettid()}"
        if msg is not None:
            string = f"{string}: {msg}"
        return string


### stm_int

class stm_int(stm):
    def _check_object(self, obj):
        assert isinstance(obj, int)

def increment(s: stm_int):
    n = s._get()
    fuzz()
    s._set(n+1)

def stm_increment(s: stm_int):
    return s.atomically(increment, s)

def test_stm_int(num_threads=1000):
    n = 0
    s = stm_int(n)
    ts = [threading.Thread(target=stm_increment, args=(s,)) for k in range(num_threads)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    r = s.get()
    #assert r == num_threads
    print(r)

### stm_dict

class stm_dict(stm):
    def _check_object(self, obj):
        assert isinstance(obj, dict)
        assert len(set(obj.values())) == 1

def increment_values(s: stm_dict):
    d = s._get()
    fuzz()
    d = {k:v+1 for k,v in d.items()}
    s._set(d)

def stm_increment_values(s: stm_dict):
    return s.atomically(increment_values, s)

def test_stm_dict(num_threads=1000):
    d = {'a': 42, 'b': 42, 'c': 42, 'd': 42}
    s = stm_dict(d)
    ts = [threading.Thread(target=stm_increment_values, args=(s,)) for k in range(num_threads)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    r = s.get()
    #s._check_object(r)
    print(r)


n = 100
test_stm_int(n)
test_stm_dict(n)
