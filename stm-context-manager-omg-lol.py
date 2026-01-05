#!/usr/bin/env python3

import os
import sys
import ast
import dis
import time
import random
import inspect
import threading
import collections

"""
    An insanely horrible attempt to implement
    Software Transactional Memory as a context manager.
"""

class STMdict(dict):

    def __init__(self, **kwds):
        super().__init__(**kwds)
        self._log = collections.defaultdict(list)
        self._all = []
        self.lock = threading.Lock()
        self.curr = None

    def __getitem__(self, item):
        self.log('__getitem__', item)
        return super().__getitem__(item)

    def __setitem__(self, item, value):
        self.log('__setitem__', item, value)
        return

    def log(self, *op):
        curr = threading.current_thread()
        item = {'op': op, 'time': time.time(), 'thread': curr, 'status': 'pending'}
        self._log[curr.name].append(item)
        with self.lock:
            self._all.append(item)
        return item

    def __enter__(self):
        self.curr = threading.current_thread()
        self.log('__xbegin__')
        return

    def __exit__(self, exc_type, exc_value, tb):
        self.log('__xend__')
        success = self.commit()
        if success:
            print(threading.current_thread(), 'success!')
            return success
        else:
            print(threading.current_thread(), 'failed')
            func, *args = exc_value.args
            try:
                exc_value.value = func(*args)
            except:
                success = False
            else:
                success = True
            finally:
                return success

    def commit(self):
        with self.lock:
            curr = threading.current_thread()
            i = 0
            # before we started
            len_all = len(self._all)
            while i < len_all:
                item = self._all[i]
                if item['status'] != 'pending':
                    i += 1
                    continue
                thread  = item['thread']
                time    = item['time']
                op      = item['op']
                method, *args = op
                if method == '__xbegin__' and thread == curr:
                    break
                else:
                    i += 1
            interval = []
            while i < len_all:
                item = self._all[i]
                if item['status'] != 'pending':
                    i += 1
                    continue
                thread  = item['thread']
                time    = item['time']
                op      = item['op']
                method, *args = op
                item['index'] = i
                interval.append(item)
                i += 1
                if method == '__xend__' and thread == curr:
                    break
                else:
                    i += 1

            # loop over interval and see if there were any write operations
            # from other threads between our __xbegin__ and __xend__
            print('=== BEGIN INTERVAL ===')
            should_commit = True
            WRITE_METHODS = ['__setattr__', '__setitem__']
            for item in interval:
                thread  = item['thread']
                status  = item['status']
                method, *args = item['op']
                print(item)
                if thread != curr and method in WRITE_METHODS and status == 'pending':
                    should_commit = False

            if should_commit:
                interval_status = 'cancelled'
                success = False
            else:
                interval_status = 'complete'
                success = True

            # either perform or cancel pending transactions
            for item in interval:
                thread  = item['thread']
                time    = item['time']
                op      = item['op']
                method, *args = op
                index   = item['index']
                if thread == curr:
                    if method in WRITE_METHODS:
                        # commit writes
                        #result = getattr(object, method)(self, *args)
                        try:
                            dict.__setitem__(self, *args)
                        except:
                            __import__('IPython').embed()
                    self._all[index]['status'] = interval_status
            print('=== ENDED INTERVAL ===')

            return success

d = STMdict(x=0)

class Retry(Exception):
    def __init__(self, *args):
        super().__init__(*args)
        self.value = None

def incr():
    retry = Retry(incr)
    with d:
        # if d['x'] == 0:
            # RUN WITH AND WITHOUT THIS SLEEP TO SEE THE HUGE DIFFERENCE
            # IN THE NUMBER OF TRANSACTION FAILURES WHEN THE COLLISION
            # TIMES ARE SPREAD OUT VS SYNCHRONIZED! :D
            time.sleep(1*random.random())
            d['x'] += 1
            raise retry
    return retry.value

threads = [threading.Thread(target=incr) for n in range(42)]
for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

print("=== BEGIN FINAL LOG ===")
# from colors import yellow, red, blue, end
red     = '\x1b[01;31m'
yellow  = '\x1b[01;33m'
blue    = '\x1b[01;34m'
end     = '\x1b[00m'

cmap = {'pending': yellow, 'cancelled': red, 'complete': blue}
for item in d._all:
    status = item['status']
    color = cmap[status]
    print(f"{color}{item}{end}")
print("=== ENDED FINAL LOG ===")

print(d['x'])

for item in d._log['Thread-70']:
    print(item)

