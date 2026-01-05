#!/usr/bin/python3

import os, sys, re, glob

# How to implement immutable or partially-immutable classes

class C(object):
    __slots__ = ['name']
c = C()
c.name          # Attribute error. We didn't set it yet.
c.name = 3      # This works, because we added __slots__ to our class
c.game          # Attribute error. We didn't set it yet.
c.game = 3      # AttributeError: 'C' object has no attribute 'game'


class D(object):
    __slots__ = ['name', 'game']
    def __init__(self):
        self.name = 'beep'
        self.game = 'fucking'


# We create classes one piece at a time, in a higher namespace
def init(self):
    self.boop = 3
    self.beep = 5

class E: pass
E.__init__ = init
e = E()
print(e.beep)
print(e.boop)



# How code objects get compiled (__get__ vs __call__)
def fucksticks(x): return x**2

fucksticks(3)               # Function called. Returns 9
fucksticks.__call__(3)      # Function called. Returns 9
fucksticks.__get__(3)       # Returns <bound method int.fucksticks of 3>
fucksticks.__get__(3)()     # Function called. Returns 9



# How to turn a dict into a simple class that behaves like a dict
# This is good because the syntax d.c is much nicer than d['c']

class Obj(object):
    def __init__(self, dic):
        self.__dict__ = dic

d = {'a': 1, 'b': 2, 'c': 3}
F = Obj(d)

F.a
F.b
F.c

[F.__getattribute__(x) for x in F.__dict__.keys()]
[x for x in F.__dict__.keys()]
[x for x in F.__dict__.values()]

[(k,v) for k,v in zip(F.__dict__.keys(), F.__dict__.values())]
F.__dict__.items()


# Lots of fun with extending types dynamically

class C: pass
c = C()
d = C()
def greaterThan(other): return True
c.__dict__['__gt__'] = greaterThan
c.__gt__(d)         # Returns True
c > d               # Raises "TypeError: unorderable types: C() < C()"


# Implementing a mutable version of the namedtuple class (named lists)

class NT(tuple):
    def __init__(self, props):
        self.__dict__ = {k:None for k in props.split()}


nt = NT("age sex race")
nt.age  = 69
nt.sex  = "f"
nt.race = "black"

# Making your objects callable:
def f(cls): print("Yo bitch!")
NT.__call__ = f
nt()


def f(cls): print("Yo bitch! I'm a %s" % cls.__repr__())
NT.__call__ = f
nt()


def myrepr(obj): return "Named Tuple"
NT.__repr__ = myrepr
nt()
