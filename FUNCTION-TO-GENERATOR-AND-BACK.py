#!/usr/bin/env python3

def g():
    yield 42

def f():
    return 42

def function_to_generator(func):
    co = func.__code__
    func.__code__ = co.replace(co_flags=co.co_flags | 0x20)
    return func

def generator_to_function(gen):
    co = gen.__code__
    gen.__code__ = co.replace(co_flags=co.co_flags & ~0x20)
    return gen

function_to_generator(f)
generator_to_function(g)

print('g is now a function:', g())

print('f is now a generator: ', end='')
fgen = f()
while True:
    try:
        print(next(fgen))
    except StopIteration as e:
        print(e)
        break
