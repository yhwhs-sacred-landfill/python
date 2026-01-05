#!/usr/bin/python3

class Property:

    def __init__(self, getter):
        # Same as:
        # Property.__get__ = lambda self, obj, objtype: getter(obj)
        cls = self.__class__
        cls.__get__ = lambda self, obj, objtype: getter(obj)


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

