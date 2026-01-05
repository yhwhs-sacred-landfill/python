#!/usr/bin/env python3

"""
    How to multiprocess an instance method.
"""

import multiprocessing as mp

class C:
    def __init__(self, name):
        self.name = name

    def foo(self):
        print(f"self.name is {self.name}")
        return self.name

    def bar(self, n):
        print(f"n={n}, self.name is {self.name}")
        return self.name

# mapping cls.func over the selves works
cs = [C('jason'), C('mei'), C('yuzheng')]
with mp.Pool(3) as pool:
    results = pool.map(C.foo, cs)

args = zip(cs, range(3))
with mp.Pool(3) as pool:
    results = pool.starmap(C.bar, args)

# mapping a bound method over a list of arguments works!
c = cs[0]
with mp.Pool(3) as pool:
    results = pool.map(c.bar, range(3))

# mapping function application over a list of [(func, *args)] works
def apply(func, *args):
    return func(*args)

import itertools
funcs = [c.bar for c in cs]
parms = range(3)
args  = [(f, a) for f,a in itertools.product(funcs, parms)]
with mp.Pool(3) as pool:
    results = pool.starmap(apply, args)

