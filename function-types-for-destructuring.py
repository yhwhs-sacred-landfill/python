#!/usr/bin/env python3

import inspect

class List(list):

    def __init__(self, l):
        super().__init__(l)

    def map(self, func):
        return Map(func)(self)

    def foldl(self, func, init):
        return FoldL(func, init)(self)

    def foldr(self, func, init):
        return FoldR(func, init)(self)

    def zipwith(self, func):
        return ZipWith(func)(self, other)


class Function:

    def __init__(self, func):
        while isinstance(func, Function):
            func = func.func
        self.func = func
        self.sig = inspect.signature(func)

    def __len__(self):
        return len(self.sig.parameters)

    def __call__(self, *args):
        return self.func(*args)

    def call(self, x):
        return self.func(x)

    def __repr__(self):
        return f"{self.__class__.__name__}({self.func.__name__})"

    def __matmul__(self, func):
        return Compose(self, func)

    def Map(self):
        return Map(self)

    def FoldL(self, binop, init):
        return FoldL(binop, init)

    def FoldR(self, binop, init):
        return FoldR(binop, init)

    def ZipWith(self):
        return ZipWith(self)


class Lambda(Function):

    """ a -> b """

    def __call__(self, x):
        return self.func(x)


class Compose(Function):

    def __init__(self, first, second):
        self.first = first
        self.second = second
        super().__init__(self.__call__)

    def __call__(self, *args):
        return self.second(self.first(*args))


class BinOp(Function):

    """ a -> a -> a """

    def __init__(self, func):
        super().__init__(func)
        if len(self) != 2:
            raise TypeError(f"not a binop: {self.sig}")

    def __call__(self, a, b):
        return self.func(a, b)


class Map(Function):

    """ (a -> b) -> [a] -> [b] """

    def __call__(self, xs):
        return List([self.func(x) for x in xs])


class Fold(Function):

    def __init__(self, func, init):
        Function.__init__(self, BinOp(func))
        self.init = init


class FoldL(Fold):

    def __call__(self, xs):
        s = self.init
        for x in xs:
            s = self.func(s, x)
        return s


class FoldR(Fold):

    def __call__(self, z, xs):
        s = self.init
        for x in reversed(xs):
            s = self.func(x, s)
        return s


class ZipWith(Function):

    """ (a -> b -> c) -> [a] -> [b] -> [c] """

    def __call__(self, xs, ys):
        return List([self.func(x, y) for x, y in zip(xs, ys)])


@Lambda
def square(x):
    return x**2

@Lambda
def incr(x):
    return x+1

from operator import add
xs = range(10)

f = square
g = incr
F = f.Map()
G = g.Map()
h = f @ g
H = h.Map()

Square = square.Map()
Sum = FoldL(add, 0)
Norm = Square @ Sum

Norm(xs)

