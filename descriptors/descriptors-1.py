#!/usr/bin/python3

# Why descriptors?
# When using property(), one quickly notices that we can't reuse the same
# property logic across different attributes. Descriptors let us reuse 
# the same logic for multiple attributes. This gives us an easier way to 
# do what property() lets us do, namely, hide getter/setter/deleter 
# calls behind normal attribute access. :)

class Descriptor:

    # The dictionary is needed to keep track of which object
    # in the Point class owns which "value" of the descriptor.
    # This is needed b/c there is only one class-level attribute Point.x,
    # which is shared between all instances of the Point class.

    # dictionary = {}           # This works too

    def __init__(self, value = 0):
        # self.dictionary = {}  # This works too, as does the next line
        # self.dictionary = {None : "None is not an instance of Point"}

        # IF WE FEEL LIKE GETTING FANCY...
        # We can use a WeakKeyDictionary instead of a normal dict to 
        # prevent a memory leak -- we don't want an instance to stay 
        # alive simply because it's in the descriptor dictionary, and 
        # otherwise completely unused.
        from weakref import WeakKeyDictionary
        self.dictionary = WeakKeyDictionary()

    def __get__(self, obj, objtype):
        return self.dictionary[obj]

    def __set__(self, obj, value):
        if value < 0:
            print("No negative values allowed. Using absolute value.")
        self.dictionary[obj] = abs(value)

    def __delete__(self, obj):
        del self


class Point:

    x = Descriptor(0)

    def __init__(self, x = 0, y = 0):
        self.x = x
        self.y = y


c = Point()

print("(c.x, c.y) == (%s, %s)" % (c.x, c.y))
(c.x, c.y) = (3, 7)
print("(c.x, c.y) == (%s, %s)" % (c.x, c.y))
(c.x, c.y) = (1, -4)
print("(c.x, c.y) == (%s, %s)" % (c.x, c.y))
(c.x, c.y) = (-8, 2)
print("(c.x, c.y) == (%s, %s)" % (c.x, c.y))
(c.x, c.y) = (-9, -8)
print("(c.x, c.y) == (%s, %s)" % (c.x, c.y))


d = Point()
(d.x, d.y) = (-3, 7)
print("(c.x, c.y) == (%s, %s)" % (c.x, c.y))
print("(d.x, d.y) == (%s, %s)" % (d.x, d.y))

