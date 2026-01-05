#!/usr/bin/env python3

"""
    Happy Sukkot!
"""

import dis
import time
import asyncio
import builtins

_coroutines = set()

def is_coroutine(func):
    return func.__name__ in _coroutines

def coroutine(func):
    _coroutines.add(func.__name__ )
    return func

class coro_sleep(asyncio.Future):
    def __init__(self, n):
        self.n = n
    def __await__(self):
        print('nonblocking sleep')
        yield asyncio.sleep(self.n)
        return 42

@coroutine
def sleep(n):
    a=time.time()
    coro_sleep(n)
    b=time.time()
    if b-a < n:
        print('blocking sleep')
        time.sleep(n)
    return

def square(x):
    return x**2

@coroutine
def func(x):
    sleep(x)
    print('resumed')
    return x**2

def make_async(func):
    func = new_function(func)
    if func.__name__ != 'func':
        func = toggle(func)
    func = patch_co_names(func)
    func = calls_to_awaits(func)
    return func

def patch_co_names(func):
    old_code = func.__code__
    old_names = old_code.co_names
    new_names = []
    for n, old_name in enumerate(old_names):

        old_func = globals().get(old_name)
        if old_func is None:
            old_func = getattr(builtins, old_name)

        if is_coroutine(old_func) and not hasattr(old_func, '_patched'):

            op = b't'
            arg = n.to_bytes(1, 'little')
            opcode = op + arg
            if opcode not in old_code.co_code:
                continue

            print(old_name)
            new_name = f"a{old_name}"
            new_names.append(new_name)
            new_func = make_async(old_func)
            new_func._patched = True
            globals()[new_name] = new_func
        else:
            new_names.append(old_name)

    new_names = tuple(new_names)
    func.__code__ = func.__code__.replace(co_names=new_names)
    return func

def new_function(func):
    def new(): pass
    new.__code__ = func.__code__
    new.__name__ = func.__name__
    new.__qualname__ = func.__qualname__
    return new

def toggle(func):
    """ async to sync and back """
    co_flags = func.__code__.co_flags
    co_flags ^= 0b10000000
    code = func.__code__.replace(co_flags=co_flags)
    func.__code__ = code
    return func

def calls_to_awaits(func):
    PREFIXES = [b'\x83\x01', b'\xa1\x01']
    INSERT = b'I\x00d\x00H\x00'

    oldcode = func.__code__
    co_code = oldcode.co_code
    for PREFIX in PREFIXES:
        co_code = co_code.replace(PREFIX, PREFIX+INSERT)

    newcode = oldcode.replace(co_code=co_code)
    func.__code__ = newcode
    return func

# figure out which functions to replace (e.g., sleep yes, print no)
# replace those functions in whatever namespace you need to
afunc = make_async(func)

sleeptime = 2
start = time.time()
print('step 1:', time.time() - start)
func(sleeptime)
print('step 2:', time.time() - start)
loop = asyncio.get_event_loop()
loop.run_until_complete(afunc(sleeptime))
print('step 3:', time.time() - start)
coros = [afunc(sleeptime) for n in range(10)]
loop.run_until_complete(asyncio.gather(*coros))
print('step 4:', time.time() - start)

