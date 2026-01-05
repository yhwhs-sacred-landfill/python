#!/usr/bin/env python3

import re
import string
import inspect

class function:

    _remap = ['__code__']

    def __new__(cls, func):

        self = super().__new__(cls)

        body = None

        if hasattr(func, 'func'):
            body = func.body
            sig  = func.sig
            name = func.name
            cons = func.cons
            if cons == 'lambda':
                func = func.body
            elif cons == 'function':
                func = func.func
            elif cons == 'instance':
                raise TypeError("Unexpected nesting")
            else:
                raise ValueError("Unexpected value of cons: {cons}")
            cons = 'instance'

        # note: this cannot be an elif.
        # func = func.cons is what allows us to reconstruct the object in the
        # same manner it was constructed originally
        if isinstance(func, str):
            body = func
            code = compile(func, 'function', 'eval')
            if len(code.co_names) > 1:
                raise NotImplementedError(f"Too complicated: {func}")
            var = code.co_names[0]
            func = eval(f"lambda {var}: eval(func)", {'func': func})
            name = 'λ'
            sig = inspect.signature(func)
            cons = 'lambda'

        else:
            name = func.__name__
            sig = inspect.signature(func)
            cons = 'function'

        self.func = func
        self.sig  = sig
        self.body = body
        self.name = name
        self.cons = cons
        return self

    def __call__(self, x):
        cls = type(x)
        has_rcall  = hasattr(x, '__rcall__')
        has_return = hasattr(x, '__return__')
        if has_rcall:
            x = cls.__rcall__(x, self)
            if has_return:
                x = cls.__return__(x)
            return x

        y = self.func(x)
        if callable(y):
            return function(y)
        else:
            return y

    def __repr__(self):
        sig = f"{self.name}{self.sig}"
        if self.body:
            sig = f"{sig}: {self.body}"
        return sig

    def __getattr__(self, attr):
        if attr in self._remap:
            return getattr(self.func, attr)
        raise AttributeError(attr)

    def __setattr__(self, attr, value):
        if attr in self._remap:
            return setattr(self.func, attr, value)
        else:
            return object.__setattr__(self, attr, value)

    def __or__(self, func):
        return compose(self, func)


class compose(function):
    def __new__(cls, *funcs):
        func = cls._composition(*funcs)
        self = function.__new__(cls, func)
        self.funcs = [function(f) for f in funcs]
        self.name = self.__class__.__name__
        return self

    @classmethod
    def _composition(cls, *funcs):
        def compose(x):
            [x := func(x) for func in funcs]
            return x
        return compose

    def __getitem__(self, i):
        return self.funcs[i]

    def __call__(self, x):
        return self._composition(x)

    def __repr__(self):
        body = ' | '.join([repr(func) for func in self.funcs])
        return f"{self.name}({body})"



constructor = classmethod

class Maybe:

    # ==========================
    # Maybe a = Just a | Nothing
    # ==========================

    sentinel = object()

    @constructor
    def just(cls, value):
        self = super().__new__(cls)
        self.value = value
        self.constructor = Maybe.just
        return self

    @constructor
    def nothing(cls):
        self = super().__new__(cls)
        self.constructor = Maybe.nothing
        return self

    def __new__(cls, value=sentinel):
        if value is cls.sentinel:
            return cls.nothing()
        else:
            return cls.just(value)

    def __repr__(self):
        if self.constructor == Maybe.nothing:
            return 'Nothing'
        if self.constructor == Maybe.just:
            return f"Just {self.value}"
        raise TypeError('__repr__')

    # ====================
    # instance Monad Maybe
    # ====================

    def __rcall__(self, func):
        func = function(func)
        cls = type(self)
        if self.constructor == Maybe.nothing:
            return self.constructor()
        if self.constructor == Maybe.just:
            return func(self.value)
        raise TypeError('__rcall__')

    @constructor
    def __return__(cls, x):
        if not hasattr(x, 'constructor'):
            return cls.just(x)
        if x.constructor == Maybe.nothing:
            return Maybe.nothing()
        if x.constructor == Maybe.just:
            return cls.just(x)
        raise TypeError('__return__')


class Log:
    def __init__(self, value):
        self.value = value
        self.log = []

    def __rcall__(self, func):
        self.log.append((f"Called", func))
        y = func(self.value)
        r = Log(y)
        r.log = self.log
        return r

@function
def square(x):
    return x**2

@function
def incr(x):
    return x+1

x = Log(4)
y = square(incr(x))

a = 42
b = Maybe()
c = Maybe(a)
ma = square(a)
mb = square(b)
mc = square(c)

print(f"Without changing the function, we now have:")
print(f"ma:", ma)
print(f"mb:", mb)
print(f"mc:", mc)

sqr = function('x**2')
inc = function('x+1')
sqi = sqr | inc


