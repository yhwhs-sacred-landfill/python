#!/usr/bin/python3

# From http://nbviewer.ipython.org/gist/ChrisBeaumont/5758381/descriptor_writeup.ipynb
# Working with descriptors is slightly awkward. Because they live at the 
# class level, every instance shares the same descriptor. This means 
# that descriptors have to manually manage different states for 
# different object instances, and need to explicitly be passed instances 
# as the first argument of the __get__, __set__, and __delete__ methods.


class Property:

    def __init__(self, getter = None, setter = None, killer = None):
        cls = self.__class__

        if getter is not None:
            cls.__get__ =    lambda self, obj, objtype: getter(obj)
        if setter is not None:
            cls.__set__ =    lambda self, obj, val:     setter(obj, val)
        if killer is not None:
            cls.__delete__ = lambda self, obj:          killer(obj)


class Square:

    def getArea(self):
        print("In getter")
        return self.length**2
    def setArea(self, val):
        print("In setter")
        self.length = val**(1/2)
    def delArea(self):
        print("In deleter")
    area = Property(getArea, setArea, delArea)


    def __init__(self, length = 0):
        self.length = length
        # This line isn't necessary, but note that the class-level area
        # property is accessible at the instance level as self.area
        # self.area   = length**2

s = Square()

s.length = 4.0
print("s.length == %s" % s.length)
print("s.area   == %s" % s.area)

s.area = 25.0
print("s.length == %s" % s.length)
print("s.area   == %s" % s.area)

del s.area

