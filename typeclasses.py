#!/usr/bin/env python3

"""
    Haskell style typeclasses in python
"""

### Abstract Objects
### Objects are to Methods as Abstract Objects are to Magic Methods

T = object

class AbstractObject:

    @classmethod
    def register(cls, obj):
        cls.instances[type(obj)] = obj

    def __class_getitem__(cls, item):
        return cls.instances[item]

    def __init_subclass__(cls):
        cls.instances = {}

class Zero(AbstractObject):
    pass

Zero.register(0)
Zero.register("")
Zero.register([])
Zero.register(())
Zero.register({})
Zero.register(set())
assert Zero[list] == []


### Abstract Functions
### Define new magic methods

class AbstractFunction:
    @classmethod
    def register(cls, obj, type):
        cls.instances[type] = obj

    def __class_getitem__(cls, item):
        return cls.instances[item]

    def __init_subclass__(cls):
        cls.instances = {}

class Add(AbstractFunction):
    def __new__(cls, a:T, b:T) -> T:
        if type(a) is not type(b):
            raise TypeError(type(a), type(b))
        t = type(a)
        return Add[t](a, b)

class Name(AbstractFunction):
    def __new__(cls, o:T) -> str:
        return Name[type(o)](o)

# AbstractFunction is pointless for magic methods that already exist
Add.register(int.__add__, int)
Add.register(str.__add__, str)
Add.register(list.__add__, list)

# But helpful to add new magic methods that don't exist.
class Person:
    def __init__(self, name, age):
        self._name = name
        self._age = age

Name.register(lambda self: str(self), int)
Name.register(lambda self: self, str)
Name.register(lambda self: self._name, Person)
assert Name(42) == '42'
assert Name('cake') == 'cake'
assert Name(Person('Dave', 42)) == 'Dave'


class D(dict):

    def __init__(self, **kwds):
        ktypes = {type(k) for k in kwds.keys()}
        vtypes = {type(k) for k in kwds.values()}
        if len(ktypes) > 1:
            raise TypeError(f"Got multiple key types: {ktypes}")
        if len(vtypes) > 1:
            raise TypeError(f"Got multiple value types: {vtypes}")
        self.ktype = ktypes.pop()
        self.vtype = vtypes.pop()
        super().__init__(**kwds)

    def reduce_keys(self, func, init=None):
        if init is None:
            init = Zero[self.ktype]
        for key in self:
            init = func(init, key)
        return init

    def reduce_values(self, func, init=None):
        if init is None:
            init = Zero[self.vtype]
        for val in self.values():
            init = func(init, val)
        return init

d = D(a=3, b=4, c=6)
d.reduce_keys(lambda a,b: a+b)
d.reduce_values(lambda a,b: a+b)

