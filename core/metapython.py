#!/usr/bin/env python2

# Python has overwriteable syntax!!!

class Listlike(list):

    def __str__(self):
        return "This is me: " + str(self.__getslice__(0,len(self)))

    def __add__(self, other):
        return [ t[0]+t[1] for t in zip(self,other) ]

    def __mul__(self, other):
        return [ t[0]*t[1] for t in zip(self,other) ]

    def __getitem__(self, item):
        return "Haha fuck you"

    def __call__(self):
        index = 0
        for item in self:
            print "Item %s is called: %s" % (index, item)
            index += 1

    def __eq__(self, other):
        from numpy import array as ar
        diffs = sum(ar(self)!=ar(other))
        if diffs <= 1:
            return "They're basically equal"
        else:
            return "Nah, they're not equal"


l = Listlike([3,4,5])
L = Listlike([10,11,12])


str(l)                      # 'This is me: [1, 2, 3]'
print l                     # This is me: [1, 2, 3]
l+L                         # [4, 6, 8]
l*L                         # [3, 8, 15]
l==L                        # "Nah, they're not equal"
l == Listlike([1,2,4])      # "They're basically equal"
l.reverse()                 # Possible because we inherited from list


x = -3
x.__hex__()                 # '-0x3'
__builtin__.abs(x)          # 3
Listlike.__dict__           # Contains all the class attributes


# import is syntactic sugar. 
# it just calls the __import__ builtin function
urllib = __import__('urllib')           # import urllib
liburl = __import__('urllib')           # import urllib as liburl
urlopen = __import__('urllib').urlopen  # from urllib import urlopen
ar = __import__('numpy').array          # from numpy import array as ar
__import__('os').system('cowsay boop')  # executes cowsay


# Why to always use isinstance instead of explicit type checks
isinstance(l, list)     # True
type(l)                 # __main__.Listlike


# Abstract base classes are like sets of axioms.
# The abstract base class for "number" just contains 
# the properties (attributes and methods) that you 
# think any number should contain or implement.


# PYTHON OBJECT HOOKS (THINGS YOU CAN CHANGE)

# The usual operators: + * / ** & ^ - +=
# Attribute access: obj.attr
# Indexing and mapping: obj[x]
# Calling a function: obj(args)
# Iteration: for item in obj:
# Truthvalue and containment tests: if obj:, if item in obj:
# Conversions: str(obj), int(obj)

# NOT PYTHON OBJECT HOOKS (THINGS YOU CAN'T CHANGE)

# Assignment (changes the namespace, not the object)
# Type checks
# Identity comparion (the "is" operator)
# and, or, not (3 and 2 returns 2; 3 or 2 returns 3; not returns boolean)
# method calls (because methods are getattr followed by call)













