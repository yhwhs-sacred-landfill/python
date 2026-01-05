#!/usr/bin/env python3

import types

def make_newfunc(func, newcode):
    newfunc = types.FunctionType(
        newcode,
        func.__globals__,
        func.__name__,
        func.__defaults__,
        func.__closure__,
    )
    newfunc.__annotations__ = func.__annotations__
    newfunc.__kwdefaults__ = func.__kwdefaults__
    return newfunc


F = lambda: 42

def f():
    N = 2
    name = 'cupcake'
    skip = 5
    ret = F()
    for n in range(N):
        if n != skip:
            print(f"{n:03d}: {name}")
    print('returning', ret)
    return ret

print(f.__code__.co_consts)

co_consts = (None, 8, 'hotdog', 5, '03d', ': ', 'returning')
newcode = f.__code__.replace(co_consts=co_consts)

g = make_newfunc(f, newcode)

f()
print('='*20)
g()

func = g
func.__globals__.update(**{'F': lambda: 69}) # modify globals
h = types.FunctionType(
    func.__code__.replace(co_varnames=('N', 'name', 'skoop', 'ret', 'n')),
    #func.__globals__,
    {**globals(), 'F': lambda: 666},
    func.__name__,
    func.__defaults__,
    func.__closure__,
)
print('='*20)
h()
