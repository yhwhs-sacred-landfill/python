#!/usr/bin/python3

class Property:

    def __init__(self, fget = None, fset = None, fdel = None):
        self.fget = fget
        self.fset = fset
        self.fdel = fdel

    def __get__(self, obj, objtype):
        if self.fget is not None:
            return self.fget(obj)

    def __set__(self, obj, val):
        if self.fset is not None:
            self.fset(obj, val)

    def __delete__(self, obj):
        if self.fdel is not None:
            self.fdel(obj)


class Square:

    def getArea(self):      return self.length**2
    def setArea(self, val): self.length = val**(1/2)
    def delArea(self):      pass
    area = Property(getArea, setArea, delArea)

    def getVol(self):       return self.length**3
    def setVol(self, val):  self.length = val**(1/3)
    def delVol(self):       pass
    volume = Property(getVol, setVol, delVol)


    def __init__(self, length = 0):
        self.length = length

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

