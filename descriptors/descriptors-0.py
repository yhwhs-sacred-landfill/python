#!/usr/bin/python3

# Descriptors are the magic underlying 
# (a) how class attributes that are functions get turned into methods,
# (b) property
# (c) classmethod
# (d) staticmethod

class mydescriptor:
    """A data descriptor that sets and returns values
       normally and prints a message logging their access."""

    def __init__(self, val=None):
        self.val  = val

    # Note: In the example below, obj is c, and self is c.x
    def __get__(self, obj, objtype):
        print('Getting descriptor on a %s' % (type(obj).__name__))
        return self.val

    def __set__(self, obj, val):
        print('Setting descriptor on a %s' % (type(obj).__name__))
        self.val = val

    def __delete__(self, obj):
        print('Killing descriptor on a %s' % (type(obj).__name__))
        del self

class Thing:
    x = mydescriptor(10)
    y = 5
    def __init__(self): pass

c = Thing()

100 if c.x == 5 else c.y
c.x = 69
100 if c.x != 5 else c.y
c.x = 666
del c.x
