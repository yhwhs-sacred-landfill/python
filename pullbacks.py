#!/usr/bin/env python3

# category: Py

from __future__ import annotations


# 1. given a pair of arrows with a common codomain

def from_str(a : str) -> tuple:
    return (a, 0.0)

def from_float(a : float) -> tuple:
    return ('CASH', a)

# 2. a pullback is a pair of arrows

def pullback(f, g):

    # 3. or like... it takes a pair of arrows

    # 3.5...  the first pair I mean

    fsig = f.__annotations__
    gsig = g.__annotations__
    fin = eval(fsig['a'])
    fout = eval(fsig['return'])
    gin = eval(gsig['a'])
    gout = eval(gsig['return'])
    assert fout is gout

    # 4. and it gives us a second pair of arrows, and I guess they compose
    #    as expected and they come from a common input-type thing.

    # So I guess they either add information that the later constructors
    # need, or maybe drop information that the later constructors don't
    # understand.

    # Here we'll add information, but we just as well could be dropping
    # it or maybe mutating it instead.

    def ticker(a:str=None):
        return 'CASH' if a is None else str(a)

    def weight(a:float=None):
        return 0.0 if a is None else float(a)

    # So the pullback is like, a constructor that works with None
    # in cases where the original two didn't.

    class pullback(fout):
        A = fin
        B = gin
        C = fout
        def __new__(cls, a:A=None, b:B=None):
            a = a or g(a)[0] # NOTE THE NEED FOR INTROSPECTION
            b = b or f(b)[1] # NOTE THE NEED FOR INTROSPECTION
            return tuple.__new__(cls, (a, b))

    return pullback


Allocation = pullback(from_str, from_float)
Allocation()
Allocation('SPY', None)
Allocation(None, 1)
Allocation('TLT', 2)

