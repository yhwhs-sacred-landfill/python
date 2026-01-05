#!/usr/bin/env python3

"""
    Todo: Make this installable, and put it on the python package index.
"""

import time
import inspect
from concurrent.futures import Future, ThreadPoolExecutor, ProcessPoolExecutor

def concurrent(func):
    sig = inspect.signature(func)
    def wrapped(*args, **kwds):
        bound = sig.bind(*args, **kwds)
        bound.apply_defaults()
        arguments = bound.arguments

        # resolve arguments as they come in
        futs = []
        for k,v in arguments.items():
            if isinstance(v, Future):
                v.add_done_callback(lambda fut: arguments.__setitem__(k, fut.result()))
                futs.append(v)

        # prepare a future to signal "all inputs ready"
        inputs = gather(*futs)

        # prepare a future to put func's result in.
        final = Value()

        inputs.add_done_callback(lambda fut: final.set_result(func(**arguments)))
        return final

    return wrapped


class Value(Future):

    nothing = object()

    def __init__(self, value=nothing):
        super().__init__()
        if value is not __class__.nothing:
            self.set_result(value)

    def __iter__(self):
        return iter(self.result())

    @concurrent
    def __add__(self, other):
        return self + other

    @concurrent
    def __mul__(self, other):
        return self * other

    def __rmul__(self, other):
        return self.__mul__(other)

    def __radd__(self, other):
        return other.__add__(other)

    def result(self):
        return resolve(super().result())


class function:

    def __init__(self, func):
        self.func = func
        self._threads   = ThreadPoolExecutor()
        self._processes = ProcessPoolExecutor()

    def _run(self, pool, *args):
        args = promote_all(*args)
        return Value(pool.submit(self.func, *args))

    def thread(self, *args):
        return self._run(self._threads, *args)

    def process(self, *args):
        return self._run(self._processes, *args)

    def __rcall__(self, *args):
        def func(*args):
            args = promote_all(*args)
            return self.func(*args)
        return function(func).thread(*args)
 
    def __call__(self, *args):
        return self.__rcall__(*args)

def promote_all(*args):
    return [promote(arg) for arg in args]

def promote(arg):
    if isinstance(arg, Value):
        return arg
    else:
        return Value(arg)

def resolve(arg):
    if isinstance(arg, list):
        return [resolve(r) for r in arg]
    elif isinstance(arg, Future):
        return resolve(arg.result())
    else:
        return arg

def gather(*futures):
    
    futures = list(futures)
    num_futures = len(futures)
    results = {}

    gatherer = Value()

    def done(fut):
        for n, future in enumerate(futures):
            if fut is future:
                break
        results[n] = fut.result()
        if len(results) == num_futures:
            gatherer.set_result(list(results.values()))

    for future in futures:
        future.add_done_callback(done)

    return gatherer


@function
def foo(n):
    print(f"foo: before sleep")
    time.sleep(3)
    print(f"foo: after sleep")
    return 3*n

@function
def bar(n):
    print(f"bar: before sleep")
    time.sleep(3)
    print(f"bar: after sleep")
    return (2/3)*n

@function
def add(args):
    print(f"add: before sleep")
    time.sleep(3)
    ret = sum(args)
    print(f"add: after sleep")
    return ret

lst = [bar(foo(n)) for n in range(10)]
fut = add(lst)
print('got:', fut.result())

#results = resolve(lst)              # this works
#results = gather(*lst).result()     # this is the same

# zomg
