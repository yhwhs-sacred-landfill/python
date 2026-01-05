#!/usr/bin/python3

# Possibly a more convenient way to use
# property than using it as a decorator.

# I find this usage a lot more explicit than the practice of decorating 
# "def x(self)" with @property, which gives rise to *new decorators*
# like x.setter and x.deleter, with which we decorate functions with the 
# same name as the original but different numbers of arguments, and 
# there's no @x.getter because we already specified the getter when we 
# decorated the original function with property. This is *much* better.


# The nice way
class C:
    def __init__(self):
        self._x = 0

    def getx(self):
        print("In getx(). val == %s" % self._x)
        return self._x
    def setx(self, value):
        print("In setx(). %s -> %s" % (self._x, value))
        self._x = value
    def delx(self):
        print("In delx(). val == %s" % self._x)
        del self._x
    x = property(getx, setx, delx, "I'm the 'x' property.")


c = C()
if c.x > 0: pass
c.x = 69
del c.x


# The weird way
class B:
    def __init__(self):
        self._x = 0

    @property
    def x(self):
        print("In getter(). val == %s" % self._x)
        return self._x

    @x.setter
    def x(self, value):
        print("In setter(). %s -> %s" % (self._x, value))
        self._x = value

    @x.deleter
    def x(self):
        print("In deleter(). val == %s" % self._x)
        del self._x

b = B()
if b.x > 0: pass
b.x = 69
del b.x


# Banging on the weird way to make it sane.
# Note, I didn't find this in any documentation, but I like it.
# This is the most syntactically clear usage of the three (four) property
# decorators that I've seen before (except in the simple case where
# we're just making an attribute read-only, since then we only need a 
# single @property decorator, which is super nice and simple)
class A:
    def __init__(self):
        self._x = 0

    x = property()
    # x = property(doc="Yo mama so fat!")
    # print(A.x.__doc__)

    @x.getter
    def x(self):
        print("In x.getter(). val == %s" % self._x)
        return self._x

    @x.setter
    def x(self, value):
        print("In x.setter(). %s -> %s" % (self._x, value))
        self._x = value

    @x.deleter
    def x(self):
        print("In x.deleter(). val == %s" % self._x)
        del self._x

a = A()
if a.x > 0: pass
a.x = 69
del a.x
