#!/usr/bin/env python3

# Let 4 be an int       # values
# Let x be an int       # value variables
# Let '{}' be a T       # type variables
# Let x be a T          # value and type variables

import builtins
from itertools import count
from functools import lru_cache
from collections import defaultdict

class Val:
    def __init__(self, value):
        self.value = value
        self.type = type(value)

    def __repr__(self):
        return f"{self.value}:{self.type.__name__}"


class Var:

    def __init__(self, name=None, type=None):
        self.name = name
        self.type = type or TypeVar()

    def set_type(self, type=None):
        if type is None:
            return self
        self.type = type
        return self

    def set(self, value=None):
        if value is None:
            return self
        if not isinstance(self.type, TypeVar):
            assert self.type == type(value)
        else:
            self.type = type(value)
        return Val(value)

    def __repr__(self):
        name = f"{self.name}:" if self.name is not None else ""
        return f"{name}{self.type.__name__}"

class TypeVar:
    def __init__(self, name='T', type=type):
        self.name = name
        self.type = type
        self.__name__ = name # compatability with specific types

    def __repr__(self):
        if self.type is type:
            return f"{self.name}"
        else:
            return f"{name}{self.type.__name__}"

class Add:

    def __init__(self, a, b):
        self.a = a
        self.b = b
        self._infer_types()

    def _infer_types(self):
        a, b = self.a, self.b
        if isinstance(a.type, TypeVar) and isinstance(b.type, TypeVar):
            assert type(a) == type(b)
            self.type = a.type
        elif isinstance(a.type, TypeVar) and not isinstance(b.type, TypeVar):
            self.type = b.type
            a.set_type(self.type)
        elif isinstance(b.type, TypeVar) and not isinstance(a.type, TypeVar):
            self.type = a.type
            b.set_type(self.type)
        else:
            assert a.type == b.type
            self.type = a.type
        return self

    def set(self, a=None, b=None):
        return Add(self.a.set(a), self.b.set(b))

    def __repr__(self):
        clsname = self.__class__.__name__
        self._infer_types()
        return f"({self.a} + {self.b}):{clsname}({self.type.__name__})"

class Swap:
    def __init__(self, l:list, i, j):
        self.l = l
        self.i = i
        self.j = j

    def __repr__(self):
        clsname = self.__class__.__name__
        return f"{clsname}"

        #l = lst.copy()
        #l[i], l[j] = l[j], l[i]
        #super().__init__(l)


x = Var('x')
y = Var('y')

z = Add(x, y)
print(z)

#x.set_type(int)
print(z)

#z.set(a=5)

#z.set(b=5)

