#!/usr/bin/env python3

import abc

class Monoid(abc.ABC):

    @classmethod
    @abc.abstractmethod
    def mzero(cls):
        raise NotImplementedError

    @abc.abstractmethod
    def mplus(self, other):
        raise NotImplementedError


class Functor(abc.ABC):

    @abc.abstractmethod
    def fmap(self, func):
        raise NotImplementedError


class Monad(abc.ABC):

    @classmethod
    @abc.abstractmethod
    def unit(cls, value):
        raise NotImplementedError

    @abc.abstractmethod
    def bind(self, func):
        raise NotImplementedError

where = dict

def instance(typecls, cls, where):
    required = set(typecls.__abstractmethods__)
    provided = set(where.keys())
    if required - provided:
        name = typecls.__name__
        raise TypeError(f"type class {name} requires: {required}")
    for name, func in where.items():
        if type(getattr(typecls, name)).__name__ == 'method':
            setattr(cls, name, classmethod(func))
        else:
            setattr(cls, name, func)
    abc.ABCMeta.register(typecls, cls)

class List(list):
    pass

listFmap = lambda self, func: List(map(func, self))
listUnit = lambda cls, value: cls([value])
listBind = lambda self, func: listFmap(self, func)
listZero = lambda cls: cls([])
listPlus = lambda self, other: self + other

instance(Functor, List,
    where(fmap=listFmap)
)

instance(Monad, List,
    where(unit=listUnit, bind=listBind)
)

instance(Monoid, List,
    where(mzero=listZero, mplus=listPlus)
)
