#!/usr/bin/python3

# From http://nbviewer.ipython.org/gist/ChrisBeaumont/5758381/descriptor_writeup.ipynb
# Working with descriptors is slightly awkward. Because they live at the 
# class level, every instance shares the same descriptor. This means 
# that descriptors have to manually manage different states for 
# different object instances, and need to explicitly be passed instances 
# as the first argument of the __get__, __set__, and __delete__ methods.


class Property:

    def __init__(self, fget = None, fset = None, fdel = None):
        cls = self.__class__
        self.fget = fget
        self.fset = fset
        self.fdel = fdel

        if fget is not None:
            cls.__get__ =    lambda self, obj, objtype: self.fget(obj)

        if fset is not None:
            cls.__set__ =    lambda self, obj, val: self.fset(obj, val)

        if fdel is not None:
            cls.__delete__ = lambda self, obj: self.fdel(obj)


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

