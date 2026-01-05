#!/usr/bin/env python3

import types

def make_newfunc(func, newclosure):
    newfunc = types.FunctionType(
        func.__code__,
        func.__globals__,
        func.__name__,
        func.__defaults__,
        newclosure,
    )
    newfunc.__annotations__ = func.__annotations__
    newfunc.__kwdefaults__ = func.__kwdefaults__
    return newfunc

def make_closure(*args):
    return tuple(types.CellType(arg) for arg in args)

def f():
    N = 2
    name = 'cupcake'
    def g(skip=5):
        for n in range(N):
            if n != skip:
                print(f"{n:03d}: {name}")
    return g

g = f()

assert f.__closure__ is None
old_closure = g.__closure__
new_closure = make_closure(7, 'hotdog')

print(old_closure)
print(new_closure)
h = make_newfunc(g, new_closure)

print(g())
print(h())
