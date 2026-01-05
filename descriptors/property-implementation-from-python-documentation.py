#!/usr/bin/python3

# From the official python documentation
# https://docs.python.org/3/howto/descriptor.html

class Property(object):

    def __init__(self, fget=None, fset=None, fdel=None, doc=None):
        self.fget = fget
        self.fset = fset
        self.fdel = fdel
        if doc is None and fget is not None:
            doc = fget.__doc__
        self.__doc__ = doc

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        if self.fget is None:
            raise AttributeError("unreadable attribute")
        return self.fget(obj)

    def __set__(self, obj, value):
        if self.fset is None:
            raise AttributeError("can't set attribute")
        self.fset(obj, value)

    def __delete__(self, obj):
        if self.fdel is None:
            raise AttributeError("can't delete attribute")
        self.fdel(obj)

    # Note to self: The next three methods are not needed
    def getter(self, fget):
        return type(self)(fget, self.fset, self.fdel, self.__doc__)

    def setter(self, fset):
        return type(self)(self.fget, fset, self.fdel, self.__doc__)

    def deleter(self, fdel):
        return type(self)(self.fget, self.fset, fdel, self.__doc__)

class Square:

    def getArea(self):
        print("In area getter")
        return self.length**2
    def setArea(self, val):
        print("In area setter")
        self.length = val**(1/2)
    def delArea(self):
        print("In area deleter")
    area = Property(getArea, setArea, delArea)

    def getVolume(self):
        print("In volume getter")
        return self.length**3
    def setVolume(self, val):
        print("In volume setter")
        self.length = val**(1/3)
    def delVolume(self):
        print("In volume deleter")
    volume = Property(getVolume, setVolume, delVolume)


    def __init__(self, length = 0):
        self.length = length
        # This line isn't necessary, but note that the class-level area
        # property is accessible at the instance level as self.area
        # self.area   = length**2

s = Square()

s.length = 4.0
print("s.length == %s" % s.length)
print("s.area   == %s" % s.area)
print("s.volume == %s" % s.volume)
print()

s.area = 25.0
print("s.length == %s" % s.length)
print("s.area   == %s" % s.area)
print("s.volume == %s" % s.volume)
print()

s.volume = 27.0
print("s.length == %s" % s.length)
print("s.area   == %s" % s.area)
print("s.volume == %s" % s.volume)

del s.area

