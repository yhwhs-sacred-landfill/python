#!/usr/bin/env python3

class T:

    __match_args__ = ()

    def __str__(self):
        return repr(self)

    def __repr__(self):
        clsname = self.__class__.__name__
        args  = ', '.join([repr(a) for a in self.args()])
        return f"{clsname}({args})"

    def args(self):
        return [getattr(self, attr) for attr in self.__match_args__]

    def list(self):
        return List(self)

    def vec(self, n):
        return Vec(self, n)

    def map(self, Tf):
        if not isinstance(self, Ts):
            raise TypeError(type(self))
        ty, *args = self.args()
        return type(self)(Tf(self.type), *args)

    def shape(self):
        return Shape(self)


class Type(T):

    __match_args__ = ('name',)

    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return self.name


class Ts(T):
    pass


class List(Ts):

    __match_args__ = ('type',)

    def __init__(self, t: T):
        self.type = t


class Vec(Ts):

    __match_args__ = ('type', 'n')

    def __init__(self, t: T, n: int):
        self.type = t
        self.n = n

    def __len__(self):
        return self.n


    def stack(self):
        t0 = self
        n0 = self.n
        t1 = t0.type
        if not isinstance(t1, Vec):
            raise TypeError(t1)
        n1 = t1.n
        return Vec(t1.type, n0*n1)

    def concat(self):
        t0 = self
        n0 = self.n
        t1 = t0.type
        if not isinstance(t1, Vec):
            raise TypeError(t1)
        n1 = t1.n
        return Vec(t1.type, n0+n1)


class Shape(list):

    def __init__(self, t):
        s = []
        n = 0
        while True:
            if type(t) is Type:
                # s.append(t.name)
                break
            elif type(t) is List:
                s.append(f"d{n}")
                n += 1
            elif type(t) is Vec:
                s.append(t.n)
            else:
                raise TypeError(t, type(t))
            t = t.type
        list.__init__(self, s)

    def __repr__(self):
        args = ', '.join(str(dim) for dim in self)
        return f"[{args}]"


a  = Type('a')
b  = a.list()
c  = b.vec(4)
d1 = c.list()
d2 = c.map(List)
e  = d2.vec(10)
f  = e.stack()

a.shape()
b.shape()
c.shape()
d1.shape()
d2.shape()
e.shape()
f.shape()

