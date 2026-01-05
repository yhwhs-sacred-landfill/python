#!/usr/bin/python3

### Weird behavior ###
# hasattr(area, "__get__") returns True inside the Square class
# hasattr(s.area, "__get__") returns False outside the Square class
# hasattr(Square.area, "__get__") gives an error outside the Square class

class myproperty:
    """A data descriptor that sets and returns values
       normally and prints a message logging their access."""

    def __init__(self):
        pass

    # Note: In the example below, obj is c, and self is c.x
    def __get__(self, obj, objtype):
        print('Getting descriptor on a %s' % (type(obj).__name__))
        return float(obj.length ** 2)

    def __set__(self, obj, val):
        print('Setting descriptor on a %s' % (type(obj).__name__))
        obj.length = (val)**(0.5)

    def __delete__(self, obj):
        print('Killing descriptor on a %s' % (type(obj).__name__))
        del self

class Square:
    length = 0
    area = myproperty()
    def __init__(self): pass

s = Square()

s.length = 4.0
print("s.length == %s" % s.length)
print("s.area   == %s" % s.area)

s.area = 25.0
print("s.length == %s" % s.length)
print("s.area   == %s" % s.area)
