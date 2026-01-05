#!/usr/bin/env python3

import sys
import inspect

# here we'll write a runner for

# 1. normal functions
def foo(x):
    return x**2

# 2. async functions
async def bar(x):
    return x**2

# 3. async functions that await some future-like object,
# i.e., any object whose __await__ method contains a yield.
class scheduler:
    def __await__(self):
        return (yield self)

async def baz(x):
    await scheduler()
    return await bar(x)

def run_coroutine(coro):
    """
    The while loop is needed to handle task-like coroutines,
    i.e., coroutines that await any object whose __await__
    method contains a yield. Those coroutines suspend when
    they hit the yield-containing __await__, and return the
    yielded result all the way back up the stack to the caller.
    """
    while True:
        try:
            yielded = coro.send(None)
        except StopIteration as e:
            return e.value

def run(func, *args, **kwds):
    if inspect.iscoroutinefunction(func):
        coro = func(*args, **kwds)
        return run_coroutine(coro)
    elif inspect.iscoroutine(func):
        return run_coroutine(func)
    else:
        return func(*args, **kwds)

assert run(foo, 4) == 16
assert run(bar, 4) == 16
assert run(baz, 4) == 16
assert run(baz(4)) == 16
assert run(bar(4)) == 16
