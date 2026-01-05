#!/usr/bin/env python3

"""
    Fully composable process based concurrency,
    with no requirement that functions or their
    arguments be serializable. Only return values
    need be serializable.
"""

import os
import pickle
import _thread
import concurrent.futures

### run_in_process_basic

def run_in_process_basic(func, *args, **kwds):
    pr, cw = os.pipe()
    cr, pw = os.pipe()
    if os.fork():
        os.close(cr)
        os.close(cw)
        r = os.fdopen(pr, 'rb')
        bytes = r.read()
        result = pickle.loads(bytes)
        return result
    else:
        os.close(pr)
        os.close(pw)
        result = func(*args, **kwds)
        bytes = pickle.dumps(result)
        w = os.fdopen(cw, 'wb')
        w.write(bytes)
        w.flush()
        w.close()
        os._exit(0)


### run_in_process

def _run_in_process_result_setter(fut, rfd):
    r = os.fdopen(rfd, 'rb')
    result = pickle.load(r)
    fut.set_result(result)
    r.close()

def run_in_process(func, *args, **kwds):
    rp, wc = os.pipe()
    rc, wp = os.pipe()
    if os.fork():
        os.close(rc)
        os.close(wc)
        future = concurrent.futures.Future()
        _thread.start_new_thread(_run_in_process_result_setter, (future, rp))
        return future
    else:
        os.close(rp)
        os.close(wp)
        result = func(*args, **kwds)
        w = os.fdopen(wc, 'wb')
        pickle.dump(result, w)
        w.close()
        os._exit(0)


import alpha

def load(ticker):
    #foo = lambda: run_in_process(alpha.polygon.load, ticker, 'minute').result()
    #df = run_in_process(foo).result()
    df = alpha.polygon.load(ticker, 'minute')
    return df

fut = run_in_process(load, 'SPY')
print(fut.result())

futs = [run_in_process(load, t) for t in ['SPY', 'TLT', 'QQQ', 'GLD']]
for fut in futs:
    print(fut.result())
