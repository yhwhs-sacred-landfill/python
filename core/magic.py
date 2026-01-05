#!/usr/bin/python3

# Exploring as many __stuff__ methods as I can find :)

# Non-interactively get all magic/non-magic methods 
# of an object (without using ipython)
class Object: pass
o = Object()
o.name = "cake"
o.game = "cock"
[x for x in sorted(o.__dir__()) if x[0:2] != '__']
[x for x in sorted(o.__dir__()) if x[0:2] == '__']

# Same as above, but do it *inside* the class
class IntrospectiveObject:
    def getMagic(self):
        return [x for x in sorted(self.__dir__()) if x[0:2] == '__']

    def getNonMagic(self):
        return [x for x in sorted(self.__dir__()) if x[0:2] != '__']

o = IntrospectiveObject()
o.name = "cake"
o.game = "cock"
o.getNonMagic()
o.getMagic()



### Alright, now let's play with individual magic methods :)

# __file__      # Seems to be identical to sys.argv[0]
print("__file__ == %s" % __file__)

def f(x = 0):
    """Just for show"""
    return x**2

# __defaults__
f.__defaults__

def F(f):
    def wrapped(x): return f(f(x))
    return wrapped

# __closure__

h = F(f)
h.__closure__
h.__closure__[0]
h.__closure__[0].cell_contents

### For __getattribute__, __setattr__, and __delattr__
f.name = 'Funky'
f.game = 'Cockfighting'

# __getattribute__
f.__getattribute__("name")

# __setattr__
f.__setattr__("lame", True)
f.lame

# __delattr__
f.__delattr__("name")

# __bool__
x = 0
x.__bool__()
x = None
x.__bool__()
x = 3
x.__bool__()

# __dict__
f.__dict__

# __dir__()
f.__dir__()

# __doc__
f.__doc__

# __ge__
x.__ge__(3)
x.__ge__(4)
f.__ge__(x)
x.__ge__(f)

# __gt__
x.__gt__(2)
x.__gt__(3)

# __le__
x.__le__(3)
x.__le__(4)
f.__le__(x)
x.__le__(f)

# __lt__
x.__lt__(2)
x.__lt__(3)
x.__lt__(4)
x.__lt__(f)
f.__lt__(x)

# __eq__
g = f
f.__eq__(g)
x.__ne__(x+1)
x.__ne__(x+1-1)
identity = lambda a: a
identity(f) == f
f.__eq__(identity(f))

# __ne__
x.__ne__(x+1)
x.__ne__(x+1-1)

# __globals__
f.__globals__

# __hash__
x.__hash__()
f.__hash__()
l = [1,2,3]
l.__hash__()

# __init__
g = f.__init__()
g == None

# __module__
f.__module__

# __name__
f.__name__ == "f"

# __qualname__
# In a class definition (not in methods), we may
# have __name__ == "__main__", 
# but __qualname__ == <Name-of-the-class>
class MyClass:
    print("__name__ == %s" % __name__)
    print("__qualname__ == %s" % __qualname__)

# __repr__
f.__repr__()

# __str__
f.__str__()
f.__repr__() == f.__str__()

# __sizeof__
f.__sizeof__()

# __weakref__
import weakref
class Object: x = 69
o = Object()
o.__weakref__
r = weakref.ref(o)
o.__weakref__
o.__weakref__().x == 69

# __abs__
x = -7
x.__abs__()

# __add__
x.__add__(10)

# __and__
x = 6
x.__and__(3) == 2

# __ceil__
x = 68
x.__ceil__()    # Pointless on integers
import fractions
fractions.Fraction(21,2).__ceil__() == 11

# __contains__
l = [3,4,5]
l.__contains__(3) == True

# __floor__
import fractions
fractions.Fraction(21,2).__floor__() == 10

# __divmod__
x = 11
x.__divmod__(4)

# __float__
x = 3
x.__float__()

# __floordiv__
x = 3
x.__floordiv__(2)

# __int__
x = 4.5
x.__int__()

# __invert__
x = 0
x.__invert__()

# __lshift__
x = 1
x.__lshift__(3) == 8

# __mod__
x = 17
x.__mod__(5) == 2

# __mul__
x = 3
x.__mul__(5) == 15

# __neg__
x = 7
x.__neg__() == -7

# __or__
x = 3
x.__or__(8) == 11

# __pow__
x = 2
x.__pow__(10)

# __round__
x = 4.5
x.__round__()
x = 4.50000000000001
x.__round__()

# __sub__
x = 10
x.__sub__(3) == 7

# __truediv__
x = 7
x.__truediv__(2)

# __trunc__
x = 4.999999
x.__trunc__() == 4

# __xor__
x = 0b1110111
y = 0b1111111
x.__xor__(y) == 1 << 3 == 8

# __radd__ 
x = 3
x.__radd__(5)

# __rand__ 
x = 5
x.__rand__(6) == 4

# __rdivmod__
x = 5
x.__rdivmod__(7)

# __rfloordiv__
x = 2
x.__rfloordiv__(11) == 5

# __rpow__
x = 2
x.__rpow__(10) == 100

# __rlshift__
x = 2
x.__rlshift__(0b11) == 0b1100 == 12

# These are all the operand-reversed versions 
# of their counterparts without the leading "r"
# __radd__
# __ror__
# __rsub__
# __rand__
# __rfloordiv__
# __rtruediv__
# __rdivmod__
# __rlshift__
# __rpow__
# __rxor__
# __rmod__
# __rrshift__
# __rmul__
# __rshift__

###################################################################
######################## Less obvious ones ########################
###################################################################

# __missing__(self, key)
# Called when a (subclass of) dict is passed a key that it doesn't have

class Dict(dict):
    def __missing__(self, key):
        if key.lower() == 'george':
            print("George isn't in at the moment.")
        elif key.lower() == 'jason':
            return "Don't tell anyone I'm in the dictionary..."

d = Dict(a=1, b=2)
d['a']
d['George']
d['Jason']      # Hidden dictionary elements :D

###################################################################

# __format__

class Thing:
    def __format__(self, *args):
        return '@'.join([arg for arg in args])

t = Thing()
t.__format__()
t.__format__('beep', 'boop')
t.__format__('hey', 'there', 'babycakes')

###################################################################

# __setformat__

# None of these seem to do anything, as expected from the documentation
x.__setformat__('double', 'IEEE, little-endian')
x.__setformat__('double', 'unknown')
x.__setformat__('double', 'IEEE, big-endian') # Not allowed on my laptop

### From help(float.__setformat__)
# __setformat__(...) method of builtins.type instance
#    float.__setformat__(typestr, fmt) -> None
#     
# You probably don't want to use this function.
# It exists mainly to be used in Python's test suite.
# typestr must be 'double' or 'float'.  fmt must be one of 'unknown',
# 'IEEE, big-endian' or 'IEEE, little-endian', and in addition can only 
# be one of the latter two if it appears to match the underlying C 
# reality. Override the automatic determination of C-level floating 
# point type. This affects how floats are converted to and from binary 
# strings.

###################################################################

# __pos__

# A bass-ackwards example, 
# a *much* cooler example, and
# a semi-practical example

### Bass-ackwards example
from decimal import Decimal
obj = Decimal('3.1415926535897932384626433832795028841971')
+obj != obj
+obj
obj

### Much cooler example
# An awesome me-relevant example from stackexchange: surreal numbers! 
# They are a superset of the reals which includes infinitesimal values 
# (+epsilon, -epsilon), where epsilon is a positive value that is 
# smaller than any other positive number, but greater than 0; and 
# infinite ones (+infinity, -infinity).

# You could define epsilon = +0, and -epsilon = -0.

# While 1/0 is still undefined, 1/epsilon = 1/+0 is +infinity, and 
# 1/-epsilon = -infinity. It is nothing more than taking limits of 1/x 
# as x aproaches 0 from the right (+) or from the left (-).

# As 0 and +0 behave differently, it makes sense that 0 != +0

# I won't implement the surreal numbers, but I'll
# implement an object for which obj != +obj
class Fumber(float):
    def __pos__(self):
        return ("%s + dx" % self)

n = Fumber(7)

### Semi-practical example
class FunList(list):
    def __pos__(self):
        return [x for x in self if x > 0]

l = FunList([1,-4,7,-3,8,3,5,-8,-6])
l
+l
['a', 'b', 'c'] +l      # Python doesn't get confused by things like this
['a', 'b', 'c'] + (+l)  # This does the intended thing

###################################################################

# __index__
# Basically identical to __int__, but with a different purpose.
# Used to allow arbitrary objects to be used as indices
# (e.g., for slicing)

# Meant to be supplied only by types that are alternative implementations
# of integers. Out of all built-in types, only int and long supply the
# __index__ method (Note to self: long was removed from python3,
# since all integers are now longs)

x.__index__()

###################################################################

# __kwdefaults__
# Used for keyword *only* arguments: 
# (http://legacy.python.org/dev/peps/pep-3102/)
# These are any arguments after a varargs (*args) argument

def f(arg1, arg2, arg3=3, *args, kw1="foo", kw2="bar", kw3="baz"): pass
f.__defaults__
f.__kwdefaults__

def g(a=1, b=2, *, z=2): pass
g.__defaults__
g.__kwdefaults__

def h(*args, a=1): pass
h.__kwdefaults__

# Here, "beep" is an example of a keyword-only argument that does *not*
# have a default value.
def i(*args, beep):
    if beep==3: print("Yep!")
    else:       print("Nope...")

i.__kwdefaults__ == None

i(3) # This fails, complaining about a missing "keyword-only argument"
i(beep=3)
i(beep=5)


###################################################################

# __getnewargs__

# This must return a tuple of arguments args which will be passed to the 
# __new__() method upon unpickling.

###################################################################

# __new__
# See my entire file of notes on __new__

###################################################################

# __reduce__        # Used in pickling and unpickling

# The __reduce__() method takes no argument and shall return either a 
# string or preferably a tuple (the returned object is often referred to 
# as the "reduce value").

# If a string is returned, the string should be interpreted as the name 
# of a global variable. It should be the object's local name relative to 
# its module; the pickle module searches the module namespace to 
# determine the object's module. This behaviour is typically useful for 
# singletons.

###################################################################

# __reduce_ex__     # Used in pickling and unpickling

# Alternatively, a __reduce_ex__() method may be defined. The only 
# difference is this method should take a single integer argument, the 
# protocol version. When defined, pickle will prefer it over the 
# __reduce__() method. In addition, __reduce__() automatically becomes a 
# synonym for the extended version. The main use for this method is to 
# provide backwards-compatible reduce values for older Python releases.

###################################################################


