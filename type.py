#!/usr/bin/env python3

import builtins
from functools import wraps, lru_cache


def memoize(func):
    f = wraps(func)
    g = lru_cache(maxsize=None)
    return f(g(func))


class type(builtins.type):

    @classmethod
    def make_type_name(meta, *ts):
        mid = ', '.join(t.__name__ for t in ts)
        return f"{meta.__name__}({mid})"


class product(type):

    @memoize
    def __new__(meta, *ts):

        def __new__(cls, *vs):
            for v, t in zip(vs, ts):
                if not isinstance(v, t):
                    raise TypeError(f"{v} is not of type {t}")
            return tuple.__new__(cls, vs)

        name = meta.make_type_name(*ts)
        dct = {'__new__': __new__}
        cls = type(name, (tuple,), dct)
        print(f"Made:", cls)
        return cls


class coproduct(type):

    @memoize
    def __new__(meta, *ts):

        def __new__(cls, v):
            istypes = [(n,t) for n,t in enumerate(ts) if isinstance(v,t)]
            if len(istypes) != 1:
                raise TypeError(f"v is not one of {ts}")
            [(n,t)] = istypes
            return tuple.__new__(cls, (t, v))

        name = meta.make_type_name(*ts)
        dct = {'__new__': __new__}
        cls = type(name, (tuple,), dct)
        print(f"Made:", cls)
        return cls


if __name__ == '__main__':

    # types are only created once
    assert product(int, str) is product(int, str)

    T = product(int, str)
    o = T(42, 'cake')
    print(o)

    T = coproduct(int, str)
    o = T(42)
    print(o)
    o = T('cake')
    print(o)

    class subtype(coproduct(int, str)):
        pass

    subtype(42)
    subtype('cake')

