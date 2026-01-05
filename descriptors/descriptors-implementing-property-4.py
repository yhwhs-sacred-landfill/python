#!/usr/bin/python3

class Property:

    @classmethod
    def set_getter(cls, getter):
        def new_getter(self, obj, objtype):
            return getter(obj)
        cls.__get__ = new_getter

    def __init__(self, getter):
        self.set_getter(getter)


class Square:

    def getArea(self):
        return self.length**2

    area = Property(getArea)

    def __init__(self, length = 0):
        self.length = length

s = Square()

s.length = 4.0
print("s.length == %s" % s.length)
print("s.area   == %s" % s.area)

s.length = 5.0
print("s.length == %s" % s.length)
print("s.area   == %s" % s.area)

