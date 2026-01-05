#!/usr/bin/python3

import operator as o

class F:

    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwargs):
        return self.func(*args, **kwargs)

    def __mul__(self, other):
        return F(lambda x: self(other(x)))

def funky(f): return F(f)

@funky
def f(x): return x**2
@funky
def g(x): return x +2

print((f*g)(5))
print((f*f)(3))
print((g*g)(65))
