#!/usr/bin/python3

class Property:

    @classmethod
    def set_getter(cls, getter):
        cls.__get__ = lambda self, obj, objtype: getter(obj)

    def __init__(self, getter):
        self.set_getter(getter)


class Square:

    @Property
    def area(self):
        return self.length**2

    def __init__(self, length = 0):
        self.length = length

s = Square()

s.length = 4.0
print("s.length == %s" % s.length)
print("s.area   == %s" % s.area)

s.length = 5.0
print("s.length == %s" % s.length)
print("s.area   == %s" % s.area)

