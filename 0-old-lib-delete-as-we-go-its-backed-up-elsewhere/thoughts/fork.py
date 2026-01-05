#!/usr/bin/env python3

import os
import sys
import pickle

def to_process(func, *args, **kwds):
    parent_r, child_w = os.pipe()
    child_r, parent_w = os.pipe()
    pid = os.fork()
    if pid == 0:
        # child
        os.close(parent_r)
        os.close(parent_w)
        result = func(*args, **kwds)
        with os.fdopen(child_w, 'wb') as fp:
            pickle.dump(result, fp)
        sys.exit(result)
    else:
        # parent
        os.close(child_r)
        os.close(child_w)
        with os.fdopen(parent_r, 'rb') as fp:
            result = pickle.load(fp)
        return result

def hello(n):
    print(f"Hello, world: {n}")
    return n

result = to_process(hello, 42)
print('result is:', result)
